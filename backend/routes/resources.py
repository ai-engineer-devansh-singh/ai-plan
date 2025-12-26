from flask import Blueprint, request, jsonify
from utils.auth import token_required
from database import get_db

resources_bp = Blueprint('resources', __name__)

@resources_bp.route('', methods=['GET'])
@token_required
def get_resources(user_id, user_email):
    """Get resource recommendations for a topic"""
    try:
        topic_name = request.args.get('topic')
        subject = request.args.get('subject')
        difficulty_level = request.args.get('difficulty_level', 'Introductory')
        resource_type = request.args.get('resource_type')
        
        if not topic_name and not subject:
            return jsonify({'error': 'topic or subject parameter is required'}), 400
        
        db = get_db()
        
        # Build query
        query = {}
        if topic_name:
            query['related_topics'] = {'$regex': topic_name, '$options': 'i'}
        if subject:
            query['subject'] = {'$regex': subject, '$options': 'i'}
        if difficulty_level:
            query['difficulty_level'] = difficulty_level
        if resource_type:
            query['resource_type'] = resource_type
        
        # Fetch resources
        resources = list(db.resources.find(query).limit(6))
        
        # Convert ObjectIds to strings
        for resource in resources:
            resource['_id'] = str(resource['_id'])
            if 'related_topics' in resource:
                resource['related_topics'] = [str(t) for t in resource['related_topics']]
        
        # If no resources found, return default recommendations
        if not resources:
            resources = get_default_resources(topic_name or subject)
        
        return jsonify({
            'resources': resources,
            'count': len(resources)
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

