from flask import Blueprint, request, jsonify
from datetime import datetime, timedelta
from bson import ObjectId
from utils.auth import token_required
from models.study_plan import StudyPlan
from models.course import Course
from ml_models.study_plan_generator import generate_study_plan

study_plans_bp = Blueprint('study_plans', __name__)

@study_plans_bp.route('', methods=['POST'])
@token_required
def create_study_plan(user_id, user_email):
    """Generate a new study plan"""
    try:
        data = request.get_json()
        
        # Validate required fields
        if not data or not isinstance(data, dict):
            return jsonify({'error': 'Invalid request data'}), 400
            
        required_fields = ['course_name', 'exam_date', 'available_hours_per_week']
        for field in required_fields:
            if field not in data or not data.get(field):
                return jsonify({'error': f'{field} is required'}), 400
        
        course_name = data['course_name'].strip()
        if not course_name:
            return jsonify({'error': 'Course name cannot be empty'}), 400
        
        # Handle date format - accept both ISO format and YYYY-MM-DD
        exam_date_str = data['exam_date']
        try:
            if 'T' in exam_date_str or 'Z' in exam_date_str:
                exam_date = datetime.fromisoformat(exam_date_str.replace('Z', '+00:00'))
            else:
                # Simple date format YYYY-MM-DD
                exam_date = datetime.strptime(exam_date_str, '%Y-%m-%d')
        except ValueError as e:
            return jsonify({'error': f'Invalid date format. Use YYYY-MM-DD format: {str(e)}'}), 400
        
        available_hours = int(data['available_hours_per_week'])
        difficulty_level = data.get('difficulty_level', 'Standard')
        
        # Validate hours
        if available_hours < 1 or available_hours > 20:
            return jsonify({'error': 'Available hours must be between 1 and 20'}), 400
        
        # Calculate plan duration
        start_date = datetime.utcnow()
        days_until_exam = (exam_date - start_date).days
        plan_duration_weeks = max(1, days_until_exam // 7)
        
        # Get or create course
        course = Course.find_or_create_by_name(course_name)
        course_id = course['_id']
        
        # Generate study plan using ML model
        topics = generate_study_plan(
            course_name=course_name,
            exam_date=exam_date,
            available_hours=available_hours,
            difficulty_level=difficulty_level,
            duration_weeks=plan_duration_weeks
        )
        
        # Create study plan document
        plan_id = StudyPlan.create_plan(
            user_id=user_id,
            course_id=course_id,
            course_name=course_name,
            exam_date=exam_date,
            start_date=start_date,
            plan_duration_weeks=plan_duration_weeks,
            difficulty_level=difficulty_level,
            available_hours_per_week=available_hours,
            topics=topics,
            notes=data.get('notes')
        )
        
        # Fetch created plan
        plan = StudyPlan.find_by_id(plan_id)
        plan['_id'] = str(plan['_id'])
        plan['user_id'] = str(plan['user_id'])
        plan['course_id'] = str(plan['course_id'])
        
        return jsonify({
            'message': 'Study plan created successfully',
            'plan': plan
        }), 201
        
    except ValueError as e:
        return jsonify({'error': f'Invalid date format: {str(e)}'}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@study_plans_bp.route('', methods=['GET'])
@token_required
def get_study_plans(user_id, user_email):
    """Get all study plans for user"""
    try:
        status = request.args.get('status', None)
        plans = StudyPlan.find_by_user(user_id, status=status)
        
        # Convert ObjectIds to strings
        for plan in plans:
            plan['_id'] = str(plan['_id'])
            plan['user_id'] = str(plan['user_id'])
            plan['course_id'] = str(plan['course_id'])
        
        return jsonify({
            'plans': plans,
            'count': len(plans)
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@study_plans_bp.route('/<plan_id>', methods=['GET'])
@token_required
def get_study_plan(plan_id, user_id, user_email):
    """Get a specific study plan"""
    try:
        plan = StudyPlan.find_by_id(plan_id)
        
        if not plan:
            return jsonify({'error': 'Study plan not found'}), 404
        
        # Check ownership
        if str(plan['user_id']) != user_id:
            return jsonify({'error': 'Unauthorized'}), 403
        
        plan['_id'] = str(plan['_id'])
        plan['user_id'] = str(plan['user_id'])
        plan['course_id'] = str(plan['course_id'])
        
        return jsonify({'plan': plan}), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@study_plans_bp.route('/<plan_id>/topics/<topic_id>/status', methods=['PUT'])
@token_required
def update_topic_status(plan_id, topic_id, user_id, user_email):
    """Update topic status in study plan"""
    try:
        data = request.get_json()
        status = data.get('status')
        
        if status not in ['not_started', 'in_progress', 'completed']:
            return jsonify({'error': 'Invalid status'}), 400
        
        plan = StudyPlan.find_by_id(plan_id)
        if not plan:
            return jsonify({'error': 'Study plan not found'}), 404
        
        if str(plan['user_id']) != user_id:
            return jsonify({'error': 'Unauthorized'}), 403
        
        StudyPlan.update_topic_status(plan_id, topic_id, status)
        
        return jsonify({'message': 'Topic status updated'}), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

