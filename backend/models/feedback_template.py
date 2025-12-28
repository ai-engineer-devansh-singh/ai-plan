from datetime import datetime
from bson import ObjectId
from database import get_db

class FeedbackTemplate:
    """Feedback Template model for MongoDB"""
    
    @staticmethod
    def create_template(score_range_min, score_range_max, emotional_tone, 
                       discipline=None, templates=None):
        """Create a new feedback template"""
        db = get_db()
        
        template_data = {
            "score_range_min": score_range_min,
            "score_range_max": score_range_max,
            "emotional_tone": emotional_tone,  # encouraging, challenging, supportive, celebratory
            "discipline": discipline,  # STEM, Humanities, Business, General, etc.
            "templates": templates or [],
            "created_at": datetime.utcnow(),
            "is_active": True
        }
        result = db.feedback_templates.insert_one(template_data)
        return result.inserted_id
    
    @staticmethod
    def find_by_id(template_id):
        """Find template by ID"""
        db = get_db()
        if isinstance(template_id, str):
            template_id = ObjectId(template_id)
        return db.feedback_templates.find_one({"_id": template_id})
    
    @staticmethod
    def find_by_score_range(score, discipline=None):
        """Find templates matching score range"""
        db = get_db()
        
        query = {
            "score_range_min": {"$lte": score},
            "score_range_max": {"$gte": score},
            "is_active": True
        }
        
        if discipline:
            query["$or"] = [
                {"discipline": discipline},
                {"discipline": None},
                {"discipline": "General"}
            ]
        
        return list(db.feedback_templates.find(query))
    
    @staticmethod
    def find_by_discipline(discipline, limit=10):
        """Find templates by discipline"""
        db = get_db()
        query = {
            "$or": [
                {"discipline": discipline},
                {"discipline": None},
                {"discipline": "General"}
            ],
            "is_active": True
        }
        return list(db.feedback_templates.find(query).limit(limit))
    
    @staticmethod
    def find_by_tone(emotional_tone, limit=10):
        """Find templates by emotional tone"""
        db = get_db()
        return list(db.feedback_templates.find({
            "emotional_tone": emotional_tone,
            "is_active": True
        }).limit(limit))
    
    @staticmethod
    def find_all(limit=100):
        """Find all active templates"""
        db = get_db()
        return list(db.feedback_templates.find({"is_active": True}).limit(limit))
    
    @staticmethod
    def get_template_for_score(score, discipline=None, emotional_tone=None):
        """Get a specific template for a score, optionally filtered by discipline and tone"""
        db = get_db()
        
        query = {
            "score_range_min": {"$lte": score},
            "score_range_max": {"$gte": score},
            "is_active": True
        }
        
        if discipline:
            query["$or"] = [
                {"discipline": discipline},
                {"discipline": None},
                {"discipline": "General"}
            ]
        
        if emotional_tone:
            query["emotional_tone"] = emotional_tone
        
        templates = list(db.feedback_templates.find(query))
        return templates

