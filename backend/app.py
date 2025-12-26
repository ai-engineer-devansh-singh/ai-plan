from flask import Flask, jsonify
from flask_cors import CORS
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from config import Config
from routes.auth import auth_bp
from routes.study_plans import study_plans_bp
from routes.quizzes import quizzes_bp
from routes.summarization import summarization_bp
from routes.resources import resources_bp
from routes.dashboard import dashboard_bp
from database import init_db
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def create_app():
    """Create and configure Flask application"""
    app = Flask(__name__)
    app.config.from_object(Config)
    
    # Initialize CORS
    CORS(app, origins=app.config['CORS_ORIGINS'])
    
    # Initialize rate limiter
    limiter = Limiter(
        app=app,
        key_func=get_remote_address,
        default_limits=[app.config['RATELIMIT_DEFAULT']]
    )
    
    # Initialize MongoDB
    try:
        init_db()
        print("[OK] MongoDB initialized successfully")
    except Exception as e:
        print(f"[WARNING] MongoDB initialization failed: {e}")
        print("[WARNING] App will start but database operations may fail")
        # Don't raise - let the app start and handle errors gracefully
    
    # Register blueprints
    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(study_plans_bp, url_prefix='/api/study-plans')
    app.register_blueprint(quizzes_bp, url_prefix='/api/quizzes')
    app.register_blueprint(summarization_bp, url_prefix='/api/summarize')
    app.register_blueprint(resources_bp, url_prefix='/api/resources')
    app.register_blueprint(dashboard_bp, url_prefix='/api/dashboard')
    
    @app.route('/api/health', methods=['GET'])
    def health_check():
        """Health check endpoint"""
        return {'status': 'healthy', 'message': 'AI Study Pal API is running'}, 200
    
    @app.errorhandler(500)
    def internal_error(error):
        """Handle internal server errors"""
        return jsonify({'error': 'Internal server error', 'details': str(error)}), 500
    
    @app.errorhandler(404)
    def not_found(error):
        """Handle 404 errors"""
        return jsonify({'error': 'Endpoint not found'}), 404
    
    return app

if __name__ == '__main__':
    import sys
    print("=" * 50)
    print("Starting AI Study Pal Backend Server...")
    print("=" * 50)
    try:
        app = create_app()
        print(f"\n[STARTING] Server starting on http://{app.config['HOST']}:{app.config['PORT']}")
        print("Press Ctrl+C to stop the server\n")
        app.run(
            host=app.config['HOST'],
            port=app.config['PORT'],
            debug=app.config['DEBUG']
        )
    except KeyboardInterrupt:
        print("\n\n👋 Server stopped by user")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Fatal error starting server: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

