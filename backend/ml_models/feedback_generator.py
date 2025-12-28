import random
import re
import sys
import os
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from models.feedback_template import FeedbackTemplate
from models.course import Course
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

class FeedbackGenerator:
    """Enhanced feedback generator with ML-based template selection"""
    
    def __init__(self):
        self.vectorizer = TfidfVectorizer(max_features=100, stop_words='english')
        self._fallback_templates = self._load_fallback_templates()
    
    def _load_fallback_templates(self):
        """Load fallback templates if database is unavailable"""
        return {
            'excellent': [
                "Outstanding work on {topic_name}! You've mastered this topic. Consider exploring advanced applications next.",
                "Excellent performance! You have a strong understanding of {topic_name}. Keep up the great work!",
                "Perfect score! You're excelling at {topic_name}. Challenge yourself with more complex problems."
            ],
            'good': [
                "Great work on {topic_name}! You're getting the hang of it. Review the missed concepts and try again.",
                "Good job! You understand most of {topic_name}. Focus on the areas you missed for even better results.",
                "Well done! You're making progress with {topic_name}. A bit more practice and you'll master it."
            ],
            'average': [
                "You're on the right track with {topic_name}! Review the key concepts and try the quiz again.",
                "Keep practicing {topic_name}! Focus on understanding the fundamentals before moving forward.",
                "Good effort! {topic_name} can be challenging. Review the explanations and try again."
            ],
            'needs_improvement': [
                "{topic_name} is challenging, but don't give up! Review the basics and try again. You can do it!",
                "Take your time with {topic_name}. Review the study materials and practice more problems.",
                "Keep working on {topic_name}! Focus on understanding the core concepts first."
            ]
        }
    
    def _get_emotional_tone(self, percentage, improvement_trend=None):
        """Determine emotional tone based on performance"""
        if percentage >= 90:
            return 'celebratory'
        elif percentage >= 70:
            if improvement_trend and improvement_trend > 0:
                return 'encouraging'
            return 'supportive'
        elif percentage >= 50:
            return 'encouraging'
        else:
            return 'supportive'
    
    def _get_discipline_from_course(self, course_id):
        """Extract discipline from course"""
        try:
            course = Course.find_by_id(course_id)
            if course:
                discipline = course.get('discipline', 'General')
                # Map common disciplines
                discipline_map = {
                    'STEM': 'STEM',
                    'Science': 'STEM',
                    'Engineering': 'STEM',
                    'Mathematics': 'STEM',
                    'Computer Science': 'STEM',
                    'Business': 'Business',
                    'Humanities': 'Humanities',
                    'Arts': 'Humanities'
                }
                return discipline_map.get(discipline, 'General')
        except:
            pass
        return 'General'
    
    def _calculate_template_similarity(self, template_text, context_text):
        """Calculate similarity between template and context using TF-IDF"""
        try:
            texts = [template_text.lower(), context_text.lower()]
            tfidf_matrix = self.vectorizer.fit_transform(texts)
            similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
            return similarity
        except:
            return 0.0
    
    def _select_best_template(self, templates, topic_name, subject, percentage):
        """Select the best template using ML-based scoring"""
        if not templates:
            return None
        
        context = f"{topic_name} {subject} {percentage}"
        scored_templates = []
        
        for template in templates:
            template_text = ' '.join(template.get('templates', ['']))
            if not template_text:
                continue
            
            # Score based on similarity
            similarity_score = self._calculate_template_similarity(template_text, context)
            
            # Bonus for matching discipline
            discipline_bonus = 0.1 if template.get('discipline') == subject else 0
            
            # Bonus for matching emotional tone
            tone = self._get_emotional_tone(percentage)
            tone_bonus = 0.1 if template.get('emotional_tone') == tone else 0
            
            total_score = similarity_score + discipline_bonus + tone_bonus
            scored_templates.append((template, total_score))
        
        # Sort by score and return best
        scored_templates.sort(key=lambda x: x[1], reverse=True)
        return scored_templates[0][0] if scored_templates else None
    
    def generate_contextual_feedback(self, percentage, topic_name, course_id, 
                                    improvement_trend=None, previous_feedback=None):
        """Generate contextual feedback using ML-based template selection"""
        try:
            # Get discipline from course
            discipline = self._get_discipline_from_course(course_id)
            
            # Get emotional tone
            tone = self._get_emotional_tone(percentage, improvement_trend)
            
            # Try to get templates from database
            db_templates = FeedbackTemplate.find_by_score_range(percentage, discipline)
            
            if db_templates:
                # Select best template using ML
                best_template = self._select_best_template(
                    db_templates, topic_name, discipline, percentage
                )
                
                if best_template and best_template.get('templates'):
                    template_text = random.choice(best_template['templates'])
                    # Format template with variables
                    feedback = template_text.format(
                        topic_name=topic_name,
                        subject=discipline,
                        topic_noun=topic_name,
                        percentage=percentage,
                        score=percentage
                    )
                    return feedback
            
            # Fallback to in-memory templates
            if percentage >= 90:
                category = 'excellent'
            elif percentage >= 70:
                category = 'good'
            elif percentage >= 50:
                category = 'average'
            else:
                category = 'needs_improvement'
            
            templates = self._fallback_templates[category]
            template_text = random.choice(templates)
            feedback = template_text.format(topic_name=topic_name)
            return feedback
            
        except Exception as e:
            # Ultimate fallback
            print(f"Error generating feedback: {e}")
            if percentage >= 70:
                return f"Great work on {topic_name}! Keep up the excellent progress."
            else:
                return f"Keep practicing {topic_name}! You're making progress."
    
    def generate_milestone_feedback(self, milestone_type, value, course_name=None):
        """Generate feedback for milestones (e.g., completion percentage)"""
        milestone_templates = {
            'completion': [
                "Amazing progress! You've completed {value}% of your study plan. Keep up the momentum!",
                "You're {value}% through your study plan! You're doing great - stay focused!",
                "Congratulations! {value}% complete. You're on track to ace this exam!"
            ],
            'streak': [
                "Incredible! You've studied for {value} days in a row. Your dedication is paying off!",
                "{value} day streak! You're building excellent study habits. Keep it up!",
                "Wow! {value} consecutive days of studying. You're unstoppable!"
            ],
            'quizzes_completed': [
                "You've completed {value} quizzes! Your practice is making you stronger.",
                "Great job completing {value} quizzes! Your understanding is improving with each one.",
                "{value} quizzes down! You're building confidence and knowledge."
            ]
        }
        
        templates = milestone_templates.get(milestone_type, [])
        if templates:
            template = random.choice(templates)
            return template.format(value=value, course_name=course_name or "this course")
        return f"Great milestone achievement! Keep up the excellent work!"


# Create singleton instance
feedback_generator = FeedbackGenerator()

# Backward compatibility function
def generate_feedback(percentage, topic_name, course_id):
    """Generate personalized feedback based on quiz performance (backward compatible)"""
    return feedback_generator.generate_contextual_feedback(percentage, topic_name, course_id)

