from flask import Blueprint, request, jsonify
from datetime import datetime
from bson import ObjectId
from utils.auth import token_required
from ml_models.summarizer import text_summarizer
from database import get_db

summarization_bp = Blueprint('summarization', __name__)

@summarization_bp.route('', methods=['POST'])
@token_required
def summarize_text(user_id, user_email):
    """Summarize text using ML model"""
    try:
        data = request.get_json()
        
        if not data.get('text'):
            return jsonify({'error': 'Text is required'}), 400
        
        text = data['text']
        compression_level = float(data.get('compression_level', 0.3))
        
        # Validate compression level
        if compression_level not in [0.2, 0.3, 0.5]:
            compression_level = 0.3
        
        # Validate text length
        if len(text) < 100:
            return jsonify({'error': 'Text must be at least 100 characters'}), 400
        
        if len(text) > 50000:
            return jsonify({'error': 'Text must be less than 50,000 characters'}), 400
        
        # Generate summary
        import time
        start_time = time.time()
        summary = text_summarizer.summarize(text, compression_level)
        processing_time = time.time() - start_time
        
        # Calculate metrics
        original_word_count = len(text.split())
        summary_word_count = len(summary.split())
        
        # Save summarization to database
        db = get_db()
        if isinstance(user_id, str):
            user_id = ObjectId(user_id)
        
        summarization_data = {
            "user_id": user_id,
            "created_at": datetime.utcnow(),
            "original_text": text[:1000],  # Store first 1000 chars
            "original_word_count": original_word_count,
            "compression_level": compression_level,
            "summary_text": summary,
            "summary_word_count": summary_word_count,
            "processing_time_seconds": round(processing_time, 2),
            "model_version": "v1.0",
            "quality_metrics": {
                "rouge_1": 0.0,  # Would calculate with reference
                "rouge_2": 0.0,
                "rouge_l": 0.0
            },
            "readability_score": 8.0,
            "file_type": "text"
        }
        
        result = db.summarizations.insert_one(summarization_data)
        summarization_id = result.inserted_id
        
        return jsonify({
            'message': 'Text summarized successfully',
            'summary': summary,
            'original_word_count': original_word_count,
            'summary_word_count': summary_word_count,
            'compression_ratio': round(summary_word_count / original_word_count, 2) if original_word_count > 0 else 0,
            'processing_time_seconds': round(processing_time, 2),
            'summarization_id': str(summarization_id)
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@summarization_bp.route('/history', methods=['GET'])
@token_required
def get_summarization_history(user_id, user_email):
    """Get user's summarization history"""
    try:
        db = get_db()
        if isinstance(user_id, str):
            user_id = ObjectId(user_id)
        
        limit = int(request.args.get('limit', 10))
        summarizations = list(db.summarizations.find({"user_id": user_id})
                             .sort("created_at", -1)
                             .limit(limit))
        
        # Convert ObjectIds to strings and clean up
        for summ in summarizations:
            summ['_id'] = str(summ['_id'])
            summ['user_id'] = str(summ['user_id'])
            # Don't send full text in list view
            if 'original_text' in summ:
                summ['original_text'] = summ['original_text'][:200] + '...' if len(summ['original_text']) > 200 else summ['original_text']
        
        return jsonify({
            'summarizations': summarizations,
            'count': len(summarizations)
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

