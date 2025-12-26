from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
import joblib
import os
import re
import random
import numpy as np
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.tag import pos_tag
import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import Config

# Download required NLTK data (only if not already downloaded)
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    try:
        nltk.download('punkt', quiet=True)
    except:
        pass

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    try:
        nltk.download('stopwords', quiet=True)
    except:
        pass

try:
    nltk.data.find('taggers/averaged_perceptron_tagger')
except LookupError:
    try:
        nltk.download('averaged_perceptron_tagger', quiet=True)
    except:
        pass

class QuizGenerator:
    """Generate quizzes using ML models"""
    
    def __init__(self):
        self.difficulty_model = None
        self.vectorizer = None
        self.scaler = None
        self.stop_words = set(stopwords.words('english')) if stopwords else set()
        self.load_models()
    
    def load_models(self):
        """Load pre-trained models"""
        model_path = os.path.join(Config.MODEL_DIR, 'difficulty_classifier.pkl')
        if os.path.exists(model_path):
            try:
                self.difficulty_model, self.vectorizer, self.scaler = joblib.load(model_path)
                print("ML model loaded successfully")
            except Exception as e:
                print(f"Error loading ML model: {e}")
                self.difficulty_model = None
                self.vectorizer = None
                self.scaler = None
        else:
            print(f"Model file not found at {model_path}. Run train_difficulty_classifier.py to train a model.")
    
    def generate_quiz(self, topic_name, course_name, difficulty_preference="Medium", num_questions=8):
        """Generate a quiz for a topic"""
        questions = []
        
        # Generate questions based on topic
        for i in range(num_questions):
            question = self._generate_question(topic_name, course_name, i)
            questions.append(question)
        
        # Classify difficulty if model available
        if self.difficulty_model:
            for question in questions:
                predicted_difficulty = self._classify_difficulty(question['question_text'])
                question['difficulty_score'] = predicted_difficulty
        
        return questions
    
    def _generate_question(self, topic_name, course_name, question_num):
        """Generate a single question"""
        from bson import ObjectId
        
        question_templates = [
            f"What is the primary concept of {topic_name}?",
            f"Which of the following best describes {topic_name}?",
            f"In {topic_name}, what is the main principle?",
            f"What is a key application of {topic_name}?",
            f"Which statement about {topic_name} is correct?",
            f"What is the relationship between {topic_name} and related concepts?",
            f"In the context of {topic_name}, what does X represent?",
            f"Which formula is used to calculate {topic_name}?"
        ]
        
        question_text = random.choice(question_templates)
        
        # Generate options
        options = self._generate_options(question_text, topic_name)
        correct_answer = options[0]['label']  # First option is correct
        
        return {
            "question_id": str(ObjectId()),
            "question_text": question_text,
            "question_type": "multiple_choice",
            "difficulty_score": 0.5,  # Default
            "options": options,
            "correct_answer": correct_answer,
            "explanation": f"This question tests understanding of {topic_name}. The correct answer demonstrates key concepts.",
            "topic_keyword": topic_name
        }
    
    def _generate_options(self, question_text, topic_name):
        """Generate multiple choice options"""
        options = [
            {"label": "A", "text": f"Correct answer related to {topic_name}", "is_correct": True},
            {"label": "B", "text": f"Plausible but incorrect option for {topic_name}", "is_correct": False},
            {"label": "C", "text": f"Common misconception about {topic_name}", "is_correct": False},
            {"label": "D", "text": f"Unrelated but similar concept to {topic_name}", "is_correct": False}
        ]
        
        # Shuffle options but keep track of correct answer
        correct_option = options[0]
        random.shuffle(options)
        
        # Ensure correct option is marked
        for opt in options:
            if opt['text'] == correct_option['text']:
                opt['is_correct'] = True
            else:
                opt['is_correct'] = False
        
        return options
    
    def extract_linguistic_features(self, text):
        """Extract linguistic features from question text (same as training)"""
        features = {}
        
        try:
            words = word_tokenize(text.lower())
            words_clean = [w for w in words if w.isalnum() and w not in self.stop_words]
        except:
            words_clean = text.lower().split()
            words_clean = [w for w in words_clean if w.isalnum() and w not in self.stop_words]
        
        features['word_count'] = len(words_clean)
        features['char_count'] = len(text)
        features['avg_word_length'] = np.mean([len(w) for w in words_clean]) if words_clean else 0
        features['unique_words'] = len(set(words_clean))
        features['unique_word_ratio'] = features['unique_words'] / features['word_count'] if features['word_count'] > 0 else 0
        
        sentences = text.split('.')
        features['sentence_count'] = len([s for s in sentences if s.strip()])
        features['avg_sentence_length'] = features['word_count'] / features['sentence_count'] if features['sentence_count'] > 0 else 0
        
        try:
            pos_tags = pos_tag(words_clean)
            noun_count = sum(1 for _, tag in pos_tags if tag.startswith('NN'))
            verb_count = sum(1 for _, tag in pos_tags if tag.startswith('VB'))
            adj_count = sum(1 for _, tag in pos_tags if tag.startswith('JJ'))
            total_pos = len(pos_tags) if pos_tags else 1
            features['noun_ratio'] = noun_count / total_pos
            features['verb_ratio'] = verb_count / total_pos
            features['adj_ratio'] = adj_count / total_pos
        except:
            features['noun_ratio'] = 0
            features['verb_ratio'] = 0
            features['adj_ratio'] = 0
        
        features['has_question_word'] = 1 if any(word in text.lower() for word in ['what', 'why', 'how', 'when', 'where', 'which', 'who']) else 0
        features['has_math_symbol'] = 1 if bool(re.search(r'[+\-*/=<>≤≥∫∑∏√]', text)) else 0
        features['has_number'] = 1 if bool(re.search(r'\d+', text)) else 0
        features['has_capital_letter'] = 1 if bool(re.search(r'[A-Z]', text)) else 0
        features['has_punctuation'] = 1 if bool(re.search(r'[.,;:!?]', text)) else 0
        features['has_prove'] = 1 if 'prove' in text.lower() or 'proof' in text.lower() else 0
        features['has_explain'] = 1 if 'explain' in text.lower() or 'describe' in text.lower() else 0
        features['has_analyze'] = 1 if 'analyze' in text.lower() or 'analysis' in text.lower() else 0
        features['has_compare'] = 1 if 'compare' in text.lower() or 'contrast' in text.lower() else 0
        features['is_definition'] = 1 if any(phrase in text.lower() for phrase in ['what is', 'what are', 'define', 'definition']) else 0
        features['is_application'] = 1 if any(phrase in text.lower() for phrase in ['calculate', 'find', 'solve', 'determine', 'compute']) else 0
        features['is_conceptual'] = 1 if any(phrase in text.lower() for phrase in ['why', 'how does', 'what causes', 'what is the relationship']) else 0
        
        return features
    
    def prepare_features(self, question_text):
        """Prepare feature vector for a single question"""
        # Extract linguistic features
        linguistic_features = self.extract_linguistic_features(question_text)
        linguistic_array = np.array([list(linguistic_features.values())])
        
        # TF-IDF features
        try:
            tfidf_features = self.vectorizer.transform([question_text])
            tfidf_dense = tfidf_features.toarray()
            
            # Combine features
            combined_features = np.hstack([linguistic_array, tfidf_dense])
            return combined_features
        except Exception as e:
            print(f"Error in feature extraction: {e}")
            return linguistic_array
    
    def _classify_difficulty(self, question_text):
        """Classify question difficulty using ML model"""
        if not self.difficulty_model or not self.vectorizer or not self.scaler:
            return 0.5  # Default medium difficulty
        
        try:
            # Prepare features
            X = self.prepare_features(question_text)
            X_scaled = self.scaler.transform(X)
            
            # Predict
            prediction = self.difficulty_model.predict(X_scaled)[0]
            probabilities = self.difficulty_model.predict_proba(X_scaled)[0]
            
            # Map to difficulty score (0=Easy, 1=Medium, 2=Hard)
            # Convert to 0-1 scale where 0=Easy, 0.5=Medium, 1=Hard
            difficulty_scores = {0: 0.33, 1: 0.5, 2: 0.67}
            base_score = difficulty_scores[prediction]
            
            # Adjust based on confidence
            confidence = max(probabilities)
            adjusted_score = base_score + (confidence - 0.5) * 0.2
            
            return max(0.0, min(1.0, adjusted_score))
        except Exception as e:
            print(f"Error classifying difficulty: {e}")
            return 0.5

# Global instance
quiz_generator = QuizGenerator()

