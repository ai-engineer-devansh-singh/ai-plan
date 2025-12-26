from flask import Blueprint, request, jsonify
from models.user import User
from utils.auth import hash_password, verify_password, generate_token
from database import get_db

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/register', methods=['POST'])
def register():
    """User registration endpoint"""
    try:
        data = request.get_json()
        
        # Validate required fields
        if not data or not data.get('email') or not data.get('password'):
            return jsonify({'error': 'Email and password are required'}), 400
        
        email = data['email'].lower().strip()
        password = data['password']
        
        # Check if user already exists
        existing_user = User.find_by_email(email)
        if existing_user:
            return jsonify({'error': 'User with this email already exists'}), 409
        
        # Validate password length
        if len(password) < 8:
            return jsonify({'error': 'Password must be at least 8 characters'}), 400
        
        # Hash password
        password_hash = hash_password(password)
        
        # Create user
        user_id = User.create_user(
            email=email,
            password_hash=password_hash,
            full_name=data.get('full_name'),
            college_email=data.get('college_email'),
            college_name=data.get('college_name'),
            major=data.get('major'),
            year=data.get('year')
        )
        
        # Generate token
        token = generate_token(user_id, email)
        
        return jsonify({
            'message': 'User registered successfully',
            'token': token,
            'user_id': str(user_id)
        }), 201
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@auth_bp.route('/login', methods=['POST'])
def login():
    """User login endpoint"""
    try:
        data = request.get_json()
        
        if not data or not data.get('email') or not data.get('password'):
            return jsonify({'error': 'Email and password are required'}), 400
        
        email = data['email'].lower().strip()
        password = data['password']
        
        # Find user
        user = User.find_by_email(email)
        if not user:
            return jsonify({'error': 'Invalid email or password'}), 401
        
        # Verify password
        if not verify_password(password, user['password_hash']):
            return jsonify({'error': 'Invalid email or password'}), 401
        
        # Update last login
        User.update_last_login(user['_id'])
        
        # Generate token
        token = generate_token(user['_id'], user['email'])
        
        return jsonify({
            'message': 'Login successful',
            'token': token,
            'user_id': str(user['_id']),
            'user': {
                'email': user['email'],
                'full_name': user.get('full_name'),
                'college_name': user.get('college_name')
            }
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

