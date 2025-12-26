from datetime import datetime
from bson import ObjectId
from database import get_db

class Course:
    """Course model for MongoDB"""
    
    @staticmethod
    def create_course(course_code, course_name, discipline="General", 
                     difficulty_level="Introductory", credit_hours=3):
        """Create a new course"""
        db = get_db()
        course_data = {
            "course_code": course_code,
            "course_name": course_name,
            "college": "General",
            "discipline": discipline,
            "difficulty_level": difficulty_level,
            "credit_hours": credit_hours,
            "typical_topics": [],
            "textbook_references": [],
            "prerequisite_courses": [],
            "created_at": datetime.utcnow(),
            "is_active": True
        }
        result = db.courses.insert_one(course_data)
        return result.inserted_id
    
    @staticmethod
    def find_by_name(course_name):
        """Find course by name"""
        db = get_db()
        return db.courses.find_one({"course_name": {"$regex": course_name, "$options": "i"}})
    
    @staticmethod
    def find_or_create_by_name(course_name):
        """Find course by name or create if doesn't exist"""
        course = Course.find_by_name(course_name)
        if not course:
            # Generate course code from name
            course_code = course_name.upper().replace(' ', '')[:10]
            course_id = Course.create_course(
                course_code=course_code,
                course_name=course_name
            )
            course = Course.find_by_id(course_id)
        return course
    
    @staticmethod
    def find_by_id(course_id):
        """Find course by ID"""
        db = get_db()
        if isinstance(course_id, str):
            course_id = ObjectId(course_id)
        return db.courses.find_one({"_id": course_id})
    
    @staticmethod
    def find_all(limit=100):
        """Find all courses"""
        db = get_db()
        return list(db.courses.find({"is_active": True}).limit(limit))

