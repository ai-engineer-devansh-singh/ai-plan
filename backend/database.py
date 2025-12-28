from pymongo import MongoClient
from pymongo.errors import ConnectionFailure
from config import Config
import logging

logger = logging.getLogger(__name__)

# Global database connection
client = None
db = None

def init_db():
    """Initialize MongoDB connection"""
    global client, db
    
    try:
        client = MongoClient(Config.MONGODB_URI, serverSelectionTimeoutMS=10000)
        # Test connection
        client.admin.command('ping')
        
        # Extract database name from URI
        # Format: mongodb+srv://user:pass@cluster/database?options
        from urllib.parse import urlparse
        parsed_uri = urlparse(Config.MONGODB_URI)
        # Get database name from path (remove leading /)
        db_name = parsed_uri.path.strip('/').split('?')[0] if parsed_uri.path else None
        
        # Use database name from URI if available, otherwise use config
        if db_name:
            db = client[db_name]
            print(f"[OK] Connected to MongoDB database: {db_name}")
            logger.info(f"Connected to MongoDB database: {db_name}")
        else:
            db = client[Config.DATABASE_NAME]
            print(f"[OK] Connected to MongoDB database: {Config.DATABASE_NAME}")
            logger.info(f"Connected to MongoDB database: {Config.DATABASE_NAME}")
        
        # Create indexes
        create_indexes()
        
    except Exception as e:
        error_msg = f"Failed to connect to MongoDB: {e}"
        logger.error(error_msg)
        print(f"[ERROR] {error_msg}")
        raise

def get_db():
    """Get database instance"""
    if db is None:
        init_db()
    return db

def create_indexes():
    """Create database indexes for performance"""
    if db is None:
        return
    
    try:
        # Users collection indexes
        db.users.create_index("email", unique=True)
        db.users.create_index("college_email")
        
        # Study plans indexes
        db.study_plans.create_index([("user_id", 1), ("exam_date", 1)])
        db.study_plans.create_index("course_id")
        db.study_plans.create_index("status")
        
        # Quiz attempts indexes
        db.quiz_attempts.create_index([("user_id", 1), ("completed_at", -1)])
        db.quiz_attempts.create_index("topic_name")
        db.quiz_attempts.create_index("course_id")
        
        # Courses indexes
        db.courses.create_index("course_code", unique=True)
        db.courses.create_index("course_name")
        db.courses.create_index("discipline")
        
        # Topics indexes
        db.topics.create_index([("course_id", 1), ("topic_name", 1)])
        db.topics.create_index("difficulty_level")
        
        # Resources indexes
        db.resources.create_index("related_topics")
        db.resources.create_index([("resource_type", 1), ("difficulty_level", 1)])
        db.resources.create_index("subject")
        
        # Feedback templates indexes
        db.feedback_templates.create_index([("score_range_min", 1), ("score_range_max", 1)])
        db.feedback_templates.create_index("discipline")
        db.feedback_templates.create_index("emotional_tone")
        db.feedback_templates.create_index("is_active")
        
        # User progress indexes
        db.user_progress.create_index([("user_id", 1), ("course_id", 1)])
        
        logger.info("Database indexes created successfully")
    except Exception as e:
        logger.warning(f"Error creating indexes: {e}")

def close_db():
    """Close database connection"""
    global client
    if client:
        client.close()
        logger.info("MongoDB connection closed")

