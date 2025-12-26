import random

def generate_feedback(percentage, topic_name, course_id):
    """Generate personalized feedback based on quiz performance"""
    
    feedback_templates = {
        'excellent': [
            f"Outstanding work on {topic_name}! You've mastered this topic. Consider exploring advanced applications next.",
            f"Excellent performance! You have a strong understanding of {topic_name}. Keep up the great work!",
            f"Perfect score! You're excelling at {topic_name}. Challenge yourself with more complex problems."
        ],
        'good': [
            f"Great work on {topic_name}! You're getting the hang of it. Review the missed concepts and try again.",
            f"Good job! You understand most of {topic_name}. Focus on the areas you missed for even better results.",
            f"Well done! You're making progress with {topic_name}. A bit more practice and you'll master it."
        ],
        'average': [
            f"You're on the right track with {topic_name}! Review the key concepts and try the quiz again.",
            f"Keep practicing {topic_name}! Focus on understanding the fundamentals before moving forward.",
            f"Good effort! {topic_name} can be challenging. Review the explanations and try again."
        ],
        'needs_improvement': [
            f"{topic_name} is challenging, but don't give up! Review the basics and try again. You can do it!",
            f"Take your time with {topic_name}. Review the study materials and practice more problems.",
            f"Keep working on {topic_name}! Focus on understanding the core concepts first."
        ]
    }
    
    # Select feedback category
    if percentage >= 90:
        category = 'excellent'
    elif percentage >= 70:
        category = 'good'
    elif percentage >= 50:
        category = 'average'
    else:
        category = 'needs_improvement'
    
    # Select random template from category
    templates = feedback_templates[category]
    feedback = random.choice(templates)
    
    return feedback

