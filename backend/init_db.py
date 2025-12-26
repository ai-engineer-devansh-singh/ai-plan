"""
Script to initialize database with sample data.
Run this after setting up MongoDB connection.
"""
from database import init_db, get_db
from models.course import Course
from datetime import datetime

def init_sample_data():
    """Initialize database with sample courses and resources"""
    db = get_db()
    
    print("Initializing database with sample data...")
    
    # Sample courses
    sample_courses = [
        {
            "course_code": "CS101",
            "course_name": "Introduction to Computer Science",
            "discipline": "STEM",
            "difficulty_level": "Introductory",
            "credit_hours": 3
        },
        {
            "course_code": "MATH101",
            "course_name": "Calculus I",
            "discipline": "STEM",
            "difficulty_level": "Introductory",
            "credit_hours": 4
        },
        {
            "course_code": "CHEM101",
            "course_name": "General Chemistry I",
            "discipline": "STEM",
            "difficulty_level": "Introductory",
            "credit_hours": 4
        },
        {
            "course_code": "PHYS101",
            "course_name": "Physics I",
            "discipline": "STEM",
            "difficulty_level": "Introductory",
            "credit_hours": 4
        },
        {
            "course_code": "BIO101",
            "course_name": "Biology I",
            "discipline": "STEM",
            "difficulty_level": "Introductory",
            "credit_hours": 3
        }
    ]
    
    # Insert courses
    for course_data in sample_courses:
        existing = db.courses.find_one({"course_code": course_data["course_code"]})
        if not existing:
            course_data["college"] = "General"
            course_data["typical_topics"] = []
            course_data["textbook_references"] = []
            course_data["prerequisite_courses"] = []
            course_data["created_at"] = datetime.utcnow()
            course_data["is_active"] = True
            db.courses.insert_one(course_data)
            print(f"Created course: {course_data['course_name']}")
        else:
            print(f"Course already exists: {course_data['course_name']}")
    
    # Sample resources
    sample_resources = [
        {
            "title": "Khan Academy - Calculus",
            "url": "https://www.khanacademy.org/math/calculus-1",
            "resource_type": "video",
            "subject": "Calculus",
            "difficulty_level": "Introductory",
            "estimated_time_minutes": 60,
            "description": "Free video tutorials on calculus",
            "is_free": True,
            "source": "Khan Academy",
            "last_verified": datetime.utcnow(),
            "url_valid": True
        },
        {
            "title": "MIT OpenCourseWare - Computer Science",
            "url": "https://ocw.mit.edu/courses/electrical-engineering-and-computer-science/",
            "resource_type": "course",
            "subject": "Computer Science",
            "difficulty_level": "Standard",
            "estimated_time_minutes": 120,
            "description": "Free online courses from MIT",
            "is_free": True,
            "source": "MIT",
            "last_verified": datetime.utcnow(),
            "url_valid": True
        }
    ]
    
    # Insert resources
    for resource in sample_resources:
        existing = db.resources.find_one({"url": resource["url"]})
        if not existing:
            resource["related_topics"] = []
            resource["quality_rating"] = 4.5
            resource["num_ratings"] = 0
            resource["source_authority"] = "high"
            resource["language"] = "English"
            db.resources.insert_one(resource)
            print(f"Created resource: {resource['title']}")
        else:
            print(f"Resource already exists: {resource['title']}")
    
    print("\nDatabase initialization complete!")

if __name__ == '__main__':
    try:
        init_db()
        init_sample_data()
    except Exception as e:
        print(f"Error initializing database: {e}")

