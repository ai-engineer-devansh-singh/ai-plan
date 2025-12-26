from datetime import datetime
from bson import ObjectId
from database import get_db

class Quiz:
    """Quiz model for MongoDB"""
    
    @staticmethod
    def create_quiz(course_id, topic_id, topic_name, difficulty, num_questions, questions):
        """Create a new quiz"""
        db = get_db()
        if isinstance(course_id, str):
            course_id = ObjectId(course_id)
        if isinstance(topic_id, str):
            topic_id = ObjectId(topic_id)
        
        quiz_data = {
            "course_id": course_id,
            "topic_id": topic_id,
            "topic_name": topic_name,
            "difficulty": difficulty,
            "num_questions": num_questions,
            "questions": questions,
            "created_at": datetime.utcnow(),
            "created_by": "system"
        }
        result = db.quizzes.insert_one(quiz_data)
        return result.inserted_id
    
    @staticmethod
    def find_by_id(quiz_id):
        """Find quiz by ID"""
        db = get_db()
        if isinstance(quiz_id, str):
            quiz_id = ObjectId(quiz_id)
        return db.quizzes.find_one({"_id": quiz_id})
    
    @staticmethod
    def find_by_topic(topic_id, difficulty=None):
        """Find quizzes by topic"""
        db = get_db()
        if isinstance(topic_id, str):
            topic_id = ObjectId(topic_id)
        
        query = {"topic_id": topic_id}
        if difficulty:
            query["difficulty"] = difficulty
        
        return list(db.quizzes.find(query).sort("created_at", -1))

class QuizAttempt:
    """Quiz Attempt model for MongoDB"""
    
    @staticmethod
    def create_attempt(user_id, quiz_id, course_id, topic_name, answers, score, 
                      total_questions, percentage, feedback, weak_topics=None):
        """Create a new quiz attempt"""
        db = get_db()
        if isinstance(user_id, str):
            user_id = ObjectId(user_id)
        if isinstance(quiz_id, str):
            quiz_id = ObjectId(quiz_id)
        if isinstance(course_id, str):
            course_id = ObjectId(course_id)
        
        # Get attempt number
        previous_attempts = db.quiz_attempts.count_documents({
            "user_id": user_id,
            "quiz_id": quiz_id
        })
        
        attempt_data = {
            "user_id": user_id,
            "quiz_id": quiz_id,
            "course_id": course_id,
            "topic_name": topic_name,
            "attempt_number": previous_attempts + 1,
            "started_at": datetime.utcnow(),
            "completed_at": datetime.utcnow(),
            "time_spent_seconds": 0,  # Calculate from frontend
            "answers": answers,
            "score": score,
            "total_questions": total_questions,
            "percentage": percentage,
            "feedback": feedback,
            "weak_topics": weak_topics or []
        }
        result = db.quiz_attempts.insert_one(attempt_data)
        
        # Update user progress
        QuizAttempt._update_user_progress(user_id, course_id, topic_name, percentage)
        
        return result.inserted_id
    
    @staticmethod
    def find_by_user(user_id, limit=10):
        """Find quiz attempts by user"""
        db = get_db()
        if isinstance(user_id, str):
            user_id = ObjectId(user_id)
        
        return list(db.quiz_attempts.find({"user_id": user_id})
                   .sort("completed_at", -1)
                   .limit(limit))
    
    @staticmethod
    def _update_user_progress(user_id, course_id, topic_name, percentage):
        """Update user progress after quiz attempt"""
        db = get_db()
        if isinstance(user_id, str):
            user_id = ObjectId(user_id)
        if isinstance(course_id, str):
            course_id = ObjectId(course_id)
        
        progress = db.user_progress.find_one({
            "user_id": user_id,
            "course_id": course_id
        })
        
        if not progress:
            # Create new progress document
            progress_data = {
                "user_id": user_id,
                "course_id": course_id,
                "total_quizzes_attempted": 1,
                "total_quiz_score": percentage,
                "average_quiz_score": percentage,
                "topics_completed": 0,
                "topics_total": 0,
                "topic_scores": {
                    topic_name: {"attempts": 1, "average": percentage}
                },
                "last_quiz_attempt": datetime.utcnow(),
                "study_streak_days": 1,
                "total_study_hours": 0,
                "improvement_percentage": 0,
                "estimated_exam_readiness": percentage / 100
            }
            db.user_progress.insert_one(progress_data)
        else:
            # Update existing progress
            total_attempts = progress.get("total_quizzes_attempted", 0) + 1
            total_score = progress.get("total_quiz_score", 0) + percentage
            avg_score = total_score / total_attempts
            
            topic_scores = progress.get("topic_scores", {})
            if topic_name in topic_scores:
                topic_data = topic_scores[topic_name]
                topic_attempts = topic_data.get("attempts", 0) + 1
                topic_avg = (topic_data.get("average", 0) * (topic_attempts - 1) + percentage) / topic_attempts
                topic_scores[topic_name] = {
                    "attempts": topic_attempts,
                    "average": topic_avg
                }
            else:
                topic_scores[topic_name] = {
                    "attempts": 1,
                    "average": percentage
                }
            
            db.user_progress.update_one(
                {"_id": progress["_id"]},
                {"$set": {
                    "total_quizzes_attempted": total_attempts,
                    "total_quiz_score": total_score,
                    "average_quiz_score": avg_score,
                    "topic_scores": topic_scores,
                    "last_quiz_attempt": datetime.utcnow(),
                    "estimated_exam_readiness": min(avg_score / 100, 1.0)
                }}
            )

