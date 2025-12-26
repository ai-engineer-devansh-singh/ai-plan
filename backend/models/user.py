from datetime import datetime
from bson import ObjectId
from database import get_db

class User:
    """User model for MongoDB"""
    
    @staticmethod
    def create_user(email, password_hash, full_name=None, college_email=None, 
                   college_name=None, major=None, year=None):
        """Create a new user"""
        db = get_db()
        user_data = {
            "email": email,
            "password_hash": password_hash,
            "full_name": full_name,
            "college_email": college_email,
            "college_name": college_name,
            "major": major,
            "year": year,
            "gpa": None,
            "profile_created_at": datetime.utcnow(),
            "last_login": None,
            "preferences": {
                "difficulty_default": "Standard",
                "study_hours_per_week": 8,
                "preferred_resource_type": ["videos", "practice_problems"],
                "timezone": "America/Los_Angeles"
            },
            "privacy": {
                "data_collection_consented": True,
                "share_progress_with_peers": False
            }
        }
        result = db.users.insert_one(user_data)
        return result.inserted_id
    
    @staticmethod
    def find_by_email(email):
        """Find user by email"""
        db = get_db()
        return db.users.find_one({"email": email})
    
    @staticmethod
    def find_by_id(user_id):
        """Find user by ID"""
        db = get_db()
        if isinstance(user_id, str):
            user_id = ObjectId(user_id)
        return db.users.find_one({"_id": user_id})
    
    @staticmethod
    def update_last_login(user_id):
        """Update last login timestamp"""
        db = get_db()
        if isinstance(user_id, str):
            user_id = ObjectId(user_id)
        db.users.update_one(
            {"_id": user_id},
            {"$set": {"last_login": datetime.utcnow()}}
        )
    
    @staticmethod
    def update_preferences(user_id, preferences):
        """Update user preferences"""
        db = get_db()
        if isinstance(user_id, str):
            user_id = ObjectId(user_id)
        db.users.update_one(
            {"_id": user_id},
            {"$set": {"preferences": preferences}}
        )

