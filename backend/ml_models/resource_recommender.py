"""
Resource Recommendation ML Model
Uses K-means clustering and relevance scoring to recommend study resources
"""
import sys
import os
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans
from sklearn.metrics.pairwise import cosine_similarity
import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
import re

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from models.resource import Resource
from database import get_db

# Download required NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt', quiet=True)

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords', quiet=True)

class ResourceRecommender:
    """ML-powered resource recommendation system"""
    
    def __init__(self, n_clusters=5):
        self.n_clusters = n_clusters
        self.vectorizer = TfidfVectorizer(
            max_features=500,
            stop_words='english',
            ngram_range=(1, 2)
        )
        self.kmeans = None
        self.resource_vectors = None
        self.resources_data = []
        self._stopwords = set(stopwords.words('english'))
    
    def _preprocess_text(self, text):
        """Preprocess text for similarity calculation"""
        if not text:
            return ""
        # Convert to lowercase
        text = text.lower()
        # Remove special characters
        text = re.sub(r'[^a-z0-9\s]', '', text)
        # Tokenize and remove stopwords
        tokens = word_tokenize(text)
        tokens = [t for t in tokens if t not in self._stopwords and len(t) > 2]
        return ' '.join(tokens)
    
    def _cluster_topics(self, resources):
        """Cluster resources using K-means based on topic similarity"""
        if len(resources) < self.n_clusters:
            return None
        
        # Prepare text data for clustering
        texts = []
        for resource in resources:
            # Combine title, description, and subject
            text = f"{resource.get('title', '')} {resource.get('description', '')} {resource.get('subject', '')}"
            processed_text = self._preprocess_text(text)
            texts.append(processed_text)
        
        if not texts or all(not t for t in texts):
            return None
        
        try:
            # Vectorize texts
            vectors = self.vectorizer.fit_transform(texts)
            
            # Perform K-means clustering
            self.kmeans = KMeans(n_clusters=min(self.n_clusters, len(resources)), 
                                random_state=42, n_init=10)
            clusters = self.kmeans.fit_predict(vectors)
            
            return clusters
        except Exception as e:
            print(f"Error in clustering: {e}")
            return None
    
    def _calculate_relevance_score(self, resource, topic_name, subject, 
                                   difficulty_level, user_preferences=None):
        """Calculate relevance score for a resource"""
        score = 0.0
        
        # 1. Topic similarity (0-0.4)
        resource_text = f"{resource.get('title', '')} {resource.get('description', '')} {resource.get('subject', '')}"
        resource_processed = self._preprocess_text(resource_text)
        topic_processed = self._preprocess_text(f"{topic_name} {subject}")
        
        if resource_processed and topic_processed:
            # Use keyword-based similarity (more reliable than TF-IDF for single comparisons)
            topic_words = set(topic_processed.split())
            resource_words = set(resource_processed.split())
            if topic_words:
                # Calculate Jaccard similarity (intersection over union)
                intersection = len(topic_words & resource_words)
                union = len(topic_words | resource_words)
                if union > 0:
                    similarity = intersection / union
                    score += similarity * 0.4
                else:
                    # Fallback: simple overlap ratio
                    overlap = intersection / len(topic_words) if topic_words else 0
                    score += overlap * 0.3
        else:
            # Basic keyword check
            if topic_name.lower() in resource_text.lower():
                score += 0.3
        
        # 2. Difficulty level match (0-0.2)
        resource_difficulty = resource.get('difficulty_level', '').lower()
        target_difficulty = difficulty_level.lower() if difficulty_level else ''
        
        difficulty_map = {
            'introductory': 0,
            'foundational': 0,
            'standard': 1,
            'intermediate': 1,
            'advanced': 2
        }
        
        resource_level = difficulty_map.get(resource_difficulty, 1)
        target_level = difficulty_map.get(target_difficulty, 1)
        
        if resource_level == target_level:
            score += 0.2
        elif abs(resource_level - target_level) == 1:
            score += 0.1
        
        # 3. Quality rating (0-0.2)
        quality_rating = resource.get('quality_rating', 0.0)
        num_ratings = resource.get('num_ratings', 0)
        
        if num_ratings > 0:
            # Normalize rating (0-5 scale to 0-0.2)
            score += (quality_rating / 5.0) * 0.2
        else:
            # Default score for unrated resources
            score += 0.05
        
        # 4. Resource type preference (0-0.1)
        if user_preferences:
            preferred_types = user_preferences.get('preferred_resource_type', [])
            resource_type = resource.get('resource_type', '')
            if resource_type in preferred_types:
                score += 0.1
        
        # 5. Source authority (0-0.1)
        authority = resource.get('source_authority', 'medium').lower()
        authority_scores = {'high': 0.1, 'medium': 0.05, 'low': 0.0}
        score += authority_scores.get(authority, 0.05)
        
        return score
    
    def _rank_resources(self, resources, scores):
        """Rank resources by relevance score"""
        # Combine resources with scores
        scored_resources = list(zip(resources, scores))
        # Sort by score (descending)
        scored_resources.sort(key=lambda x: x[1], reverse=True)
        return scored_resources
    
    def recommend_resources(self, topic_name, subject, difficulty_level=None, 
                           user_preferences=None, limit=6):
        """Recommend resources based on topic, subject, and user preferences"""
        try:
            # Fetch resources from database
            db = get_db()
            
            # Build query
            query = {}
            if subject:
                query['subject'] = {'$regex': subject, '$options': 'i'}
            
            # Fetch all matching resources
            all_resources = list(db.resources.find(query).limit(100))
            
            if not all_resources:
                # Fallback: try broader search
                all_resources = list(db.resources.find({}).limit(50))
            
            if not all_resources:
                return []
            
            # Cluster resources if we have enough
            if len(all_resources) >= self.n_clusters:
                clusters = self._cluster_topics(all_resources)
                if clusters is not None:
                    # Find cluster that best matches the topic
                    topic_text = self._preprocess_text(f"{topic_name} {subject}")
                    if topic_text:
                        try:
                            topic_vector = self.vectorizer.transform([topic_text])
                            cluster_centers = self.kmeans.cluster_centers_
                            # Find closest cluster
                            distances = cosine_similarity(topic_vector, cluster_centers)[0]
                            best_cluster = np.argmax(distances)
                            # Filter resources from best cluster
                            clustered_resources = [r for r, c in zip(all_resources, clusters) 
                                                  if c == best_cluster]
                            if clustered_resources:
                                all_resources = clustered_resources
                        except:
                            pass  # Fall back to all resources
            
            # Calculate relevance scores
            scored_resources = []
            for resource in all_resources:
                score = self._calculate_relevance_score(
                    resource, topic_name, subject, difficulty_level, user_preferences
                )
                scored_resources.append((resource, score))
            
            # Rank and return top resources
            scored_resources.sort(key=lambda x: x[1], reverse=True)
            
            # Convert ObjectIds to strings and format
            results = []
            for resource, score in scored_resources[:limit]:
                resource['_id'] = str(resource['_id'])
                if 'related_topics' in resource:
                    resource['related_topics'] = [str(t) for t in resource['related_topics']]
                resource['relevance_score'] = round(score, 3)
                results.append(resource)
            
            return results
            
        except Exception as e:
            print(f"Error in resource recommendation: {e}")
            import traceback
            traceback.print_exc()
            # Fallback: return basic resources
            try:
                basic_resources = Resource.find_relevant(
                    subject=subject,
                    topic_name=topic_name,
                    difficulty_level=difficulty_level,
                    limit=limit
                )
                for resource in basic_resources:
                    resource['_id'] = str(resource['_id'])
                return basic_resources
            except:
                return []


# Create singleton instance
resource_recommender = ResourceRecommender()

