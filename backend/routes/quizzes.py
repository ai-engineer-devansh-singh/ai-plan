from flask import Blueprint, request, jsonify
from bson import ObjectId
from utils.auth import token_required
from models.quiz import Quiz, QuizAttempt
from models.course import Course
from models.study_plan import StudyPlan
from ml_models.quiz_generator import quiz_generator

quizzes_bp = Blueprint('quizzes', __name__)

@quizzes_bp.route('', methods=['POST'])
@token_required
def create_quiz(user_id, user_email):
    """Generate a new quiz"""
    try:
        data = request.get_json()
        
        # Validate required fields
        if not data.get('course_name') or not data.get('topic_name'):
            return jsonify({'error': 'course_name and topic_name are required'}), 400
        
        course_name = data['course_name']
        topic_name = data['topic_name']
        difficulty = data.get('difficulty', 'Medium')
        num_questions = int(data.get('num_questions', 8))
        
        # Validate num_questions
        if num_questions < 5 or num_questions > 15:
            return jsonify({'error': 'Number of questions must be between 5 and 15'}), 400
        
        # Get or create course
        course = Course.find_or_create_by_name(course_name)
        course_id = course['_id']
        
        # Generate topic_id (simplified - in production, fetch from topics collection)
        topic_id = ObjectId()
        
        # Generate quiz using ML model
        questions = quiz_generator.generate_quiz(
            topic_name=topic_name,
            course_name=course_name,
            difficulty_preference=difficulty,
            num_questions=num_questions
        )
        
        # Create quiz document
        quiz_id = Quiz.create_quiz(
            course_id=course_id,
            topic_id=topic_id,
            topic_name=topic_name,
            difficulty=difficulty,
            num_questions=num_questions,
            questions=questions
        )
        
        # Fetch created quiz
        quiz = Quiz.find_by_id(quiz_id)
        quiz['_id'] = str(quiz['_id'])
        quiz['course_id'] = str(quiz['course_id'])
        quiz['topic_id'] = str(quiz['topic_id'])
        
        return jsonify({
            'message': 'Quiz generated successfully',
            'quiz': quiz
        }), 201
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@quizzes_bp.route('/<quiz_id>/submit', methods=['POST'])
@token_required
def submit_quiz(quiz_id, user_id, user_email):
    """Submit quiz answers and get results"""
    try:
        data = request.get_json()
        answers = data.get('answers', [])  # List of {question_id: answer}
        
        # Get quiz
        quiz = Quiz.find_by_id(quiz_id)
        if not quiz:
            return jsonify({'error': 'Quiz not found'}), 404
        
        # Ensure course_id is ObjectId (not string) for database queries
        if isinstance(quiz.get('course_id'), str):
            quiz['course_id'] = ObjectId(quiz['course_id'])
        
        # Calculate score
        correct_count = 0
        answer_details = []
        
        for question in quiz['questions']:
            question_id = str(question['question_id'])
            user_answer = answers.get(question_id)
            correct_answer = question['correct_answer']
            is_correct = user_answer == correct_answer
            
            if is_correct:
                correct_count += 1
            
            answer_details.append({
                'question_id': question_id,
                'user_answer': user_answer,
                'correct_answer': correct_answer,
                'is_correct': is_correct,
                'explanation': question.get('explanation', ''),
                'question_text': question['question_text']
            })
        
        score = correct_count
        total_questions = len(quiz['questions'])
        percentage = (score / total_questions * 100) if total_questions > 0 else 0
        
        # Generate feedback using enhanced ML model
        from ml_models.feedback_generator import feedback_generator
        
        # Try to get improvement trend from user progress
        improvement_trend = None
        try:
            from models.quiz import QuizAttempt
            previous_attempts = QuizAttempt.find_by_user(user_id, limit=5)
            if len(previous_attempts) >= 2:
                # Calculate trend (simple: compare last two attempts)
                recent_scores = [a.get('percentage', 0) for a in previous_attempts[:2]]
                if len(recent_scores) == 2:
                    improvement_trend = recent_scores[0] - recent_scores[1]
        except:
            pass
        
        feedback = feedback_generator.generate_contextual_feedback(
            percentage=percentage,
            topic_name=quiz['topic_name'],
            course_id=quiz['course_id'],
            improvement_trend=improvement_trend
        )
        
        # Identify weak topics
        weak_topics = []
        if percentage < 70:
            weak_topics = [quiz['topic_name']]
        
        # Create quiz attempt
        attempt_id = QuizAttempt.create_attempt(
            user_id=user_id,
            quiz_id=quiz_id,
            course_id=quiz['course_id'],
            topic_name=quiz['topic_name'],
            answers=answer_details,
            score=score,
            total_questions=total_questions,
            percentage=percentage,
            feedback=feedback,
            weak_topics=weak_topics
        )
        
        # Update study plan progress if quiz is passed (>=70%)
        if percentage >= 70:
            try:
                # Get course_name from course_id
                from models.course import Course
                course = Course.find_by_id(quiz['course_id'])
                course_name = None
                if course:
                    course_name = course.get('course_name')
                    print(f"Found course: {course_name} for course_id: {quiz['course_id']}")
                else:
                    print(f"WARNING: Could not find course for course_id: {quiz['course_id']}")
                
                print(f"Updating study plan progress: user_id={user_id}, course_id={quiz['course_id']}, topic_name={quiz['topic_name']}, course_name={course_name}")
                updated_plans = StudyPlan.update_topic_status_by_name(
                    user_id=user_id,
                    course_id=quiz['course_id'],
                    topic_name=quiz['topic_name'],
                    status='completed',
                    course_name=course_name
                )
                print(f"Updated {len(updated_plans)} study plan(s): {updated_plans}")
                if len(updated_plans) == 0:
                    print(f"WARNING: No study plans were updated! This might mean:")
                    print(f"  - No active study plans found for user_id={user_id}")
                    print(f"  - Course ID mismatch (quiz course_id={quiz['course_id']} doesn't match study plan course_id)")
                    print(f"  - Topic name mismatch (quiz topic_name='{quiz['topic_name']}' doesn't match any topics in study plans)")
            except Exception as e:
                # Log error but don't fail the quiz submission
                import traceback
                print(f"Error updating study plan progress: {str(e)}")
                print(traceback.format_exc())
        
        return jsonify({
            'message': 'Quiz submitted successfully',
            'score': score,
            'total_questions': total_questions,
            'percentage': round(percentage, 2),
            'feedback': feedback,
            'answers': answer_details,
            'weak_topics': weak_topics,
            'attempt_id': str(attempt_id)
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@quizzes_bp.route('/<quiz_id>', methods=['GET'])
@token_required
def get_quiz(quiz_id, user_id, user_email):
    """Get quiz details"""
    try:
        quiz = Quiz.find_by_id(quiz_id)
        if not quiz:
            return jsonify({'error': 'Quiz not found'}), 404
        
        # Remove correct answers for security (only show in results)
        for question in quiz['questions']:
            question.pop('correct_answer', None)
            for option in question.get('options', []):
                option.pop('is_correct', None)
        
        quiz['_id'] = str(quiz['_id'])
        quiz['course_id'] = str(quiz['course_id'])
        quiz['topic_id'] = str(quiz['topic_id'])
        
        return jsonify({'quiz': quiz}), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@quizzes_bp.route('/attempts', methods=['GET'])
@token_required
def get_quiz_attempts(user_id, user_email):
    """Get user's quiz attempts"""
    try:
        limit = int(request.args.get('limit', 10))
        attempts = QuizAttempt.find_by_user(user_id, limit=limit)
        
        # Convert ObjectIds to strings
        for attempt in attempts:
            attempt['_id'] = str(attempt['_id'])
            attempt['user_id'] = str(attempt['user_id'])
            attempt['quiz_id'] = str(attempt['quiz_id'])
            attempt['course_id'] = str(attempt['course_id'])
        
        return jsonify({
            'attempts': attempts,
            'count': len(attempts)
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

