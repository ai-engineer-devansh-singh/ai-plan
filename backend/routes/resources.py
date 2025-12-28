from flask import Blueprint, request, jsonify
from utils.auth import token_required
from database import get_db
from models.user import User
from ml_models.resource_recommender import resource_recommender

resources_bp = Blueprint('resources', __name__)

@resources_bp.route('', methods=['GET'])
@token_required
def get_resources(user_id, user_email):
    """Get ML-powered resource recommendations for a topic"""
    try:
        topic_name = request.args.get('topic')
        subject = request.args.get('subject')
        difficulty_level = request.args.get('difficulty_level', 'Introductory')
        limit = int(request.args.get('limit', 6))
        
        if not topic_name and not subject:
            return jsonify({'error': 'topic or subject parameter is required'}), 400
        
        # Get user preferences if available
        user_preferences = None
        try:
            user = User.find_by_id(user_id)
            if user and 'preferences' in user:
                user_preferences = user['preferences']
        except:
            pass
        
        # Use ML-powered resource recommender
        resources = resource_recommender.recommend_resources(
            topic_name=topic_name or '',
            subject=subject or '',
            difficulty_level=difficulty_level,
            user_preferences=user_preferences,
            limit=limit
        )
        
        # If no resources found, return default recommendations
        if not resources:
            resources = get_default_resources(topic_name or subject)
        
        return jsonify({
            'resources': resources,
            'count': len(resources),
            'method': 'ml_powered'
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

def get_default_resources(topic):
    """Return default resource recommendations"""
    default_resources = [
        {
            '_id': 'default1',
            'title': f'{topic} - Khan Academy',
            'url': 'https://www.khanacademy.org',
            'resource_type': 'video',
            'subject': topic,
            'difficulty_level': 'Introductory',
            'estimated_time_minutes': 45,
            'description': f'Comprehensive video tutorials on {topic}',
            'is_free': True
        },
        {
            '_id': 'default2',
            'title': f'{topic} - Practice Problems',
            'url': 'https://www.khanacademy.org',
            'resource_type': 'practice_problems',
            'subject': topic,
            'difficulty_level': 'Introductory',
            'estimated_time_minutes': 30,
            'description': f'Practice problems and exercises for {topic}',
            'is_free': True
        }
    ]
    return default_resources

