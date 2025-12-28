"""
Script to initialize database with sample data.
Run this after setting up MongoDB connection.
"""
from database import init_db, get_db
from models.course import Course
from models.resource import Resource
from models.feedback_template import FeedbackTemplate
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
    
    # Sample resources (expanded)
    sample_resources = [
        {
            "title": "Khan Academy - Calculus",
            "url": "https://www.khanacademy.org/math/calculus-1",
            "resource_type": "video",
            "subject": "Calculus",
            "difficulty_level": "Introductory",
            "estimated_time_minutes": 60,
            "description": "Free video tutorials on calculus covering limits, derivatives, and integrals",
            "is_free": True,
            "source": "Khan Academy",
            "source_authority": "high",
            "language": "English"
        },
        {
            "title": "MIT OpenCourseWare - Computer Science",
            "url": "https://ocw.mit.edu/courses/electrical-engineering-and-computer-science/",
            "resource_type": "course",
            "subject": "Computer Science",
            "difficulty_level": "Standard",
            "estimated_time_minutes": 120,
            "description": "Free online courses from MIT covering algorithms, data structures, and programming",
            "is_free": True,
            "source": "MIT",
            "source_authority": "high",
            "language": "English"
        },
        {
            "title": "Coursera - Data Structures and Algorithms",
            "url": "https://www.coursera.org/specializations/data-structures-algorithms",
            "resource_type": "course",
            "subject": "Computer Science",
            "difficulty_level": "Standard",
            "estimated_time_minutes": 180,
            "description": "Comprehensive course on data structures and algorithms with hands-on practice",
            "is_free": False,
            "source": "Coursera",
            "source_authority": "high",
            "language": "English"
        },
        {
            "title": "Khan Academy - Chemistry",
            "url": "https://www.khanacademy.org/science/chemistry",
            "resource_type": "video",
            "subject": "Chemistry",
            "difficulty_level": "Introductory",
            "estimated_time_minutes": 90,
            "description": "Video tutorials on general chemistry topics including atoms, molecules, and reactions",
            "is_free": True,
            "source": "Khan Academy",
            "source_authority": "high",
            "language": "English"
        },
        {
            "title": "Physics Classroom - Mechanics",
            "url": "https://www.physicsclassroom.com/class",
            "resource_type": "article",
            "subject": "Physics",
            "difficulty_level": "Introductory",
            "estimated_time_minutes": 45,
            "description": "Interactive tutorials on physics mechanics with practice problems",
            "is_free": True,
            "source": "Physics Classroom",
            "source_authority": "medium",
            "language": "English"
        },
        {
            "title": "Practice Problems - Mathematics",
            "url": "https://www.mathway.com",
            "resource_type": "practice_problems",
            "subject": "Mathematics",
            "difficulty_level": "Standard",
            "estimated_time_minutes": 30,
            "description": "Step-by-step solutions to math problems across various topics",
            "is_free": True,
            "source": "Mathway",
            "source_authority": "medium",
            "language": "English"
        },
        {
            "title": "Crash Course - Biology",
            "url": "https://www.youtube.com/playlist?list=PL3EED4C1D684D3ADF",
            "resource_type": "video",
            "subject": "Biology",
            "difficulty_level": "Introductory",
            "estimated_time_minutes": 60,
            "description": "Engaging video series covering biology fundamentals",
            "is_free": True,
            "source": "Crash Course",
            "source_authority": "high",
            "language": "English"
        },
        {
            "title": "Wolfram Alpha - Computational Knowledge",
            "url": "https://www.wolframalpha.com",
            "resource_type": "interactive",
            "subject": "Mathematics",
            "difficulty_level": "Standard",
            "estimated_time_minutes": 20,
            "description": "Computational knowledge engine for solving math and science problems",
            "is_free": True,
            "source": "Wolfram",
            "source_authority": "high",
            "language": "English"
        }
    ]
    
    # Insert resources using Resource model
    for resource_data in sample_resources:
        existing = db.resources.find_one({"url": resource_data["url"]})
        if not existing:
            Resource.create_resource(
                title=resource_data["title"],
                url=resource_data["url"],
                resource_type=resource_data["resource_type"],
                subject=resource_data["subject"],
                difficulty_level=resource_data["difficulty_level"],
                estimated_time_minutes=resource_data["estimated_time_minutes"],
                description=resource_data["description"],
                source=resource_data["source"],
                source_authority=resource_data["source_authority"],
                is_free=resource_data["is_free"],
                language=resource_data["language"],
                quality_rating=4.5,
                num_ratings=0
            )
            print(f"Created resource: {resource_data['title']}")
        else:
            print(f"Resource already exists: {resource_data['title']}")
    
    # Initialize feedback templates
    print("\nInitializing feedback templates...")
    
    feedback_templates = [
        # Excellent performance (90-100)
        {
            "score_range_min": 90,
            "score_range_max": 100,
            "emotional_tone": "celebratory",
            "discipline": "STEM",
            "templates": [
                "Outstanding work on {topic_name}! You've mastered {subject}. Consider exploring advanced applications next.",
                "Excellent performance! You have a strong understanding of {topic_name}. Keep up the great work!",
                "Perfect score! You're excelling at {topic_name}. Challenge yourself with more complex problems.",
                "Amazing! You've achieved {percentage}% on {topic_name}. You're ready for advanced topics!"
            ]
        },
        {
            "score_range_min": 90,
            "score_range_max": 100,
            "emotional_tone": "celebratory",
            "discipline": "General",
            "templates": [
                "Outstanding work on {topic_name}! You've mastered this topic. Consider exploring advanced applications next.",
                "Excellent performance! You have a strong understanding of {topic_name}. Keep up the great work!",
                "Perfect score! You're excelling at {topic_name}. Challenge yourself with more complex problems."
            ]
        },
        # Good performance (70-89)
        {
            "score_range_min": 70,
            "score_range_max": 89,
            "emotional_tone": "encouraging",
            "discipline": "STEM",
            "templates": [
                "Great work on {topic_name}! You're getting the hang of {subject}. Review the missed concepts and try again.",
                "Good job! You understand most of {topic_name}. Focus on the areas you missed for even better results.",
                "Well done! You're making progress with {topic_name}. A bit more practice and you'll master it.",
                "Solid performance! You scored {percentage}% on {topic_name}. Review the explanations to improve further."
            ]
        },
        {
            "score_range_min": 70,
            "score_range_max": 89,
            "emotional_tone": "encouraging",
            "discipline": "General",
            "templates": [
                "Great work on {topic_name}! You're getting the hang of it. Review the missed concepts and try again.",
                "Good job! You understand most of {topic_name}. Focus on the areas you missed for even better results.",
                "Well done! You're making progress with {topic_name}. A bit more practice and you'll master it."
            ]
        },
        # Average performance (50-69)
        {
            "score_range_min": 50,
            "score_range_max": 69,
            "emotional_tone": "encouraging",
            "discipline": "STEM",
            "templates": [
                "You're on the right track with {topic_name}! Review the key concepts and try the quiz again.",
                "Keep practicing {topic_name}! Focus on understanding the fundamentals before moving forward.",
                "Good effort! {topic_name} can be challenging. Review the explanations and try again.",
                "You scored {percentage}% on {topic_name}. Review the study materials and practice more problems."
            ]
        },
        {
            "score_range_min": 50,
            "score_range_max": 69,
            "emotional_tone": "encouraging",
            "discipline": "General",
            "templates": [
                "You're on the right track with {topic_name}! Review the key concepts and try the quiz again.",
                "Keep practicing {topic_name}! Focus on understanding the fundamentals before moving forward.",
                "Good effort! {topic_name} can be challenging. Review the explanations and try again."
            ]
        },
        # Needs improvement (0-49)
        {
            "score_range_min": 0,
            "score_range_max": 49,
            "emotional_tone": "supportive",
            "discipline": "STEM",
            "templates": [
                "{topic_name} is challenging, but don't give up! Review the basics and try again. You can do it!",
                "Take your time with {topic_name}. Review the study materials and practice more problems.",
                "Keep working on {topic_name}! Focus on understanding the core concepts first.",
                "You scored {percentage}% on {topic_name}. Don't be discouraged - review the fundamentals and try again."
            ]
        },
        {
            "score_range_min": 0,
            "score_range_max": 49,
            "emotional_tone": "supportive",
            "discipline": "General",
            "templates": [
                "{topic_name} is challenging, but don't give up! Review the basics and try again. You can do it!",
                "Take your time with {topic_name}. Review the study materials and practice more problems.",
                "Keep working on {topic_name}! Focus on understanding the core concepts first."
            ]
        }
    ]
    
    # Insert feedback templates
    for template_data in feedback_templates:
        existing = db.feedback_templates.find_one({
            "score_range_min": template_data["score_range_min"],
            "score_range_max": template_data["score_range_max"],
            "discipline": template_data["discipline"],
            "emotional_tone": template_data["emotional_tone"]
        })
        if not existing:
            FeedbackTemplate.create_template(
                score_range_min=template_data["score_range_min"],
                score_range_max=template_data["score_range_max"],
                emotional_tone=template_data["emotional_tone"],
                discipline=template_data["discipline"],
                templates=template_data["templates"]
            )
            print(f"Created feedback template: {template_data['emotional_tone']} ({template_data['score_range_min']}-{template_data['score_range_max']}%) - {template_data['discipline']}")
        else:
            print(f"Feedback template already exists: {template_data['emotional_tone']} ({template_data['score_range_min']}-{template_data['score_range_max']}%)")
    
    # Create indexes for feedback templates
    try:
        db.feedback_templates.create_index([("score_range_min", 1), ("score_range_max", 1)])
        db.feedback_templates.create_index("discipline")
        db.feedback_templates.create_index("emotional_tone")
        print("Created indexes for feedback_templates collection")
    except Exception as e:
        print(f"Note: Index creation for feedback_templates: {e}")
    
    print("\nDatabase initialization complete!")

if __name__ == '__main__':
    try:
        init_db()
        init_sample_data()
    except Exception as e:
        print(f"Error initializing database: {e}")

