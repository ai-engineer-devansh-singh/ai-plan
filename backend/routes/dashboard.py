from flask import Blueprint, request, jsonify
from utils.auth import token_required
from models.study_plan import StudyPlan
from models.quiz import QuizAttempt
from database import get_db
from bson import ObjectId

dashboard_bp = Blueprint('dashboard', __name__)

@dashboard_bp.route('', methods=['GET'])
@token_required
def get_dashboard(user_id, user_email):
    """Get dashboard data for user"""
    try:
        db = get_db()
        
        # Convert user_id to ObjectId for queries
        user_id_obj = ObjectId(user_id) if isinstance(user_id, str) else user_id
        
        print(f"Dashboard request for user_id: {user_id} (type: {type(user_id)})")
        
        # Get active study plans - use string user_id for find_by_user
        active_plans = StudyPlan.find_by_user(user_id, status='active')
        print(f"Found {len(active_plans)} active plans for user {user_id}")
        for plan in active_plans:
            plan['_id'] = str(plan['_id'])
            plan['user_id'] = str(plan['user_id'])
            plan['course_id'] = str(plan['course_id'])
        
        # Get recent quiz attempts
        recent_attempts = QuizAttempt.find_by_user(user_id, limit=5)
        for attempt in recent_attempts:
            attempt['_id'] = str(attempt['_id'])
            attempt['user_id'] = str(attempt['user_id'])
            attempt['quiz_id'] = str(attempt['quiz_id'])
            attempt['course_id'] = str(attempt['course_id'])
        
        # Get user progress summary - use ObjectId for query
        progress_docs = list(db.user_progress.find({"user_id": user_id_obj}))
        total_quizzes = sum(p.get('total_quizzes_attempted', 0) for p in progress_docs)
        avg_score = 0
        if progress_docs:
            total_score = sum(p.get('average_quiz_score', 0) for p in progress_docs)
            avg_score = total_score / len(progress_docs) if progress_docs else 0
        
        # Calculate total study hours (simplified)
        total_study_hours = sum(p.get('total_study_hours', 0) for p in progress_docs)
        
        # Quick stats
        stats = {
            'active_plans': len(active_plans),
            'total_quizzes_taken': total_quizzes,
            'average_quiz_score': round(avg_score, 1),
            'total_study_hours': round(total_study_hours, 1),
            'topics_completed': sum(p.get('topics_completed', 0) for p in progress_docs)
        }
        
        # Convert progress docs ObjectIds to strings
        for progress in progress_docs:
            progress['_id'] = str(progress['_id'])
            progress['user_id'] = str(progress['user_id'])
            progress['course_id'] = str(progress['course_id'])
        
        return jsonify({
            'stats': stats,
            'active_plans': active_plans,
            'recent_quiz_attempts': recent_attempts,
            'progress': progress_docs
        }), 200
        
    except Exception as e:
        import traceback
        error_details = traceback.format_exc()
        print(f"Dashboard error: {error_details}")
        return jsonify({'error': str(e), 'details': error_details}), 500

