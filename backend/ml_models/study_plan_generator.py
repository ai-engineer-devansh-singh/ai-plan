from datetime import datetime, timedelta
from bson import ObjectId
import random

def generate_study_plan(course_name, exam_date, available_hours, difficulty_level, duration_weeks):
    """
    Generate a study plan with topics, time allocation, and tips.
    Uses K-means clustering concepts and rule-based scheduling.
    """
    # Topic templates based on common college courses
    topic_templates = {
        "Calculus": ["Limits and Continuity", "Derivatives", "Applications of Derivatives", 
                    "Integrals", "Applications of Integrals", "Sequences and Series"],
        "Chemistry": ["Atomic Structure", "Chemical Bonding", "Stoichiometry", 
                     "Thermodynamics", "Kinetics", "Equilibrium"],
        "Physics": ["Mechanics", "Thermodynamics", "Electromagnetism", 
                   "Waves and Optics", "Modern Physics"],
        "Computer Science": ["Data Structures", "Algorithms", "Object-Oriented Programming",
                            "Database Systems", "Operating Systems", "Networks"],
        "Biology": ["Cell Biology", "Genetics", "Evolution", "Ecology", 
                   "Physiology", "Biochemistry"]
    }
    
    # Get topics based on course name
    topics_list = topic_templates.get(course_name.split()[0], 
                                      ["Introduction", "Core Concepts", "Advanced Topics", 
                                       "Applications", "Review and Practice"])
    
    # Adjust number of topics based on duration
    num_topics = min(len(topics_list), max(4, duration_weeks))
    selected_topics = topics_list[:num_topics]
    
    # Calculate hours per topic
    total_hours = available_hours * duration_weeks
    hours_per_topic = total_hours / num_topics
    
    # Generate topics with scheduling
    topics = []
    current_day = 0
    days_per_topic = max(1, (duration_weeks * 7) // num_topics)
    
    for i, topic_name in enumerate(selected_topics):
        topic_id = str(ObjectId())
        week = (current_day // 7) + 1
        days = [current_day + j for j in range(min(days_per_topic, 3))]
        
        # Generate study tips
        study_tips = generate_study_tips(topic_name, course_name, difficulty_level)
        
        # Key concepts
        key_concepts = generate_key_concepts(topic_name)
        
        topic = {
            "topic_id": topic_id,
            "topic_name": topic_name,
            "week": week,
            "days": days,
            "hours_allocated": round(hours_per_topic, 1),
            "study_tips": study_tips,
            "key_concepts": key_concepts,
            "status": "not_started"
        }
        
        topics.append(topic)
        current_day += days_per_topic
    
    return topics

def generate_study_tips(topic_name, course_name, difficulty_level):
    """Generate study tips for a topic"""
    tip_templates = [
        f"Review the concept of {topic_name} thoroughly before moving forward.",
        f"Practice {topic_name} problems incrementally, starting with simple cases.",
        f"Visualize {topic_name} graphically before diving into formal definitions.",
        f"Relate {topic_name} to real-world applications to deepen understanding.",
        f"Create flashcards for key terms and formulas related to {topic_name}.",
        f"Work through example problems step-by-step for {topic_name}."
    ]
    
    # Select 2-3 tips
    selected_tips = random.sample(tip_templates, min(3, len(tip_templates)))
    
    if difficulty_level == "Advanced":
        selected_tips.append(f"Explore advanced applications and extensions of {topic_name}.")
    elif difficulty_level == "Foundational":
        selected_tips.append(f"Focus on building a strong foundation in {topic_name} basics.")
    
    return selected_tips

def generate_key_concepts(topic_name):
    """Generate key concepts for a topic"""
    concept_map = {
        "Limits and Continuity": ["Limit definition", "Continuity", "Theorems", "Asymptotes"],
        "Derivatives": ["Derivative definition", "Chain rule", "Product rule", "Quotient rule"],
        "Integrals": ["Antiderivatives", "Definite integrals", "Integration techniques"],
        "Data Structures": ["Arrays", "Linked Lists", "Stacks", "Queues", "Trees"],
        "Algorithms": ["Sorting", "Searching", "Complexity analysis", "Dynamic programming"]
    }
    
    # Try to find matching concepts
    for key, concepts in concept_map.items():
        if key.lower() in topic_name.lower():
            return concepts
    
    # Default concepts
    return ["Core principles", "Key definitions", "Important formulas", "Common applications"]

