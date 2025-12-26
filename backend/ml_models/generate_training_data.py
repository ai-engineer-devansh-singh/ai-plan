"""
Generate realistic training data for quiz difficulty classification.
This script creates a diverse dataset of educational questions with difficulty labels.
"""
import random
import json
import os
import sys

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import Config

# Real-world educational questions across different subjects and difficulty levels
TRAINING_QUESTIONS = {
    "Easy": [
        # Math - Easy
        "What is 2 + 2?",
        "What is the square root of 9?",
        "What is 5 multiplied by 3?",
        "What is the value of 10 divided by 2?",
        "What is the area of a square with side length 4?",
        "What is the perimeter of a rectangle with length 5 and width 3?",
        "What is 3 to the power of 2?",
        "What is the sum of 7 and 8?",
        
        # Science - Easy
        "What is the chemical symbol for water?",
        "How many planets are in our solar system?",
        "What is the largest planet in our solar system?",
        "What gas do plants absorb from the atmosphere?",
        "What is the freezing point of water in Celsius?",
        "What is the speed of light?",
        "What is the smallest unit of matter?",
        "What is the primary source of energy for Earth?",
        
        # History - Easy
        "In which year did World War II end?",
        "Who was the first President of the United States?",
        "What is the capital of France?",
        "Which country is known as the Land of the Rising Sun?",
        "What was the name of the ship that brought the Pilgrims to America?",
        "Who invented the telephone?",
        "What is the longest river in the world?",
        "Which ancient civilization built the pyramids?",
        
        # Computer Science - Easy
        "What does CPU stand for?",
        "What is the binary representation of the number 5?",
        "What is the most common programming language for web development?",
        "What does HTML stand for?",
        "What is a variable in programming?",
        "What is the purpose of a loop in programming?",
        "What does API stand for?",
        "What is the difference between RAM and ROM?",
        
        # General Knowledge - Easy
        "What is the capital of England?",
        "How many days are in a week?",
        "What is the largest ocean on Earth?",
        "What is the main ingredient in bread?",
        "What is the opposite of hot?",
        "What do bees produce?",
        "What is the fastest land animal?",
        "What is the study of weather called?",
    ],
    
    "Medium": [
        # Math - Medium
        "If f(x) = x^2 + 3x - 2, what is f(3)?",
        "What is the derivative of x^3 with respect to x?",
        "Solve for x: 2x + 5 = 15",
        "What is the slope of the line passing through points (2, 3) and (5, 9)?",
        "What is the integral of 2x with respect to x?",
        "What is the limit of (x^2 - 4) / (x - 2) as x approaches 2?",
        "What is the value of sin(30 degrees)?",
        "What is the area of a circle with radius 5?",
        "What is the derivative of sin(x)?",
        "What is the solution to the quadratic equation x^2 - 5x + 6 = 0?",
        
        # Science - Medium
        "What is the process by which plants convert light energy into chemical energy?",
        "What is the difference between mitosis and meiosis?",
        "What is the pH of a neutral solution?",
        "What is the relationship between force, mass, and acceleration?",
        "What is the difference between an element and a compound?",
        "What is the function of mitochondria in a cell?",
        "What is the law of conservation of energy?",
        "What is the difference between an acid and a base?",
        "What is the process of DNA replication?",
        "What is the relationship between frequency and wavelength?",
        
        # Computer Science - Medium
        "What is the time complexity of binary search?",
        "What is the difference between a stack and a queue?",
        "What is recursion in programming?",
        "What is the purpose of a hash table?",
        "What is object-oriented programming?",
        "What is the difference between SQL and NoSQL databases?",
        "What is the purpose of version control systems like Git?",
        "What is the difference between HTTP and HTTPS?",
        "What is a RESTful API?",
        "What is the difference between synchronous and asynchronous programming?",
        
        # History - Medium
        "What were the main causes of World War I?",
        "What was the significance of the Battle of Gettysburg?",
        "What was the Renaissance and when did it occur?",
        "What was the impact of the Industrial Revolution?",
        "What were the main differences between the North and South during the Civil War?",
        "What was the purpose of the Magna Carta?",
        "What was the Cold War and when did it occur?",
        "What was the significance of the French Revolution?",
        "What was the impact of the printing press on society?",
        "What were the main causes of the Great Depression?",
    ],
    
    "Hard": [
        # Math - Hard
        "Prove that the limit of (sin x)/x as x approaches 0 equals 1 using the squeeze theorem.",
        "What is the solution to the differential equation dy/dx = y with initial condition y(0) = 1?",
        "Using the chain rule, find the derivative of f(x) = sin(x^2 + 3x).",
        "Evaluate the integral ∫(x^2 * e^x) dx using integration by parts.",
        "Prove that the sum of the first n natural numbers is n(n+1)/2 using mathematical induction.",
        "What is the Taylor series expansion of e^x around x = 0?",
        "Find the eigenvalues and eigenvectors of the matrix [[3, 1], [1, 3]].",
        "Using L'Hôpital's rule, evaluate the limit of (e^x - 1 - x) / x^2 as x approaches 0.",
        "What is the solution to the system of linear equations: 2x + 3y = 7, x - y = 1?",
        "Prove that the function f(x) = x^3 is continuous at every point using the epsilon-delta definition.",
        
        # Science - Hard
        "Explain the mechanism of action of enzymes in biochemical reactions, including the lock-and-key and induced-fit models.",
        "Describe the process of protein synthesis from DNA to functional protein, including transcription and translation.",
        "Explain the difference between covalent and ionic bonds, and provide examples of each.",
        "What is the relationship between entropy and the second law of thermodynamics?",
        "Explain the photoelectric effect and its significance in quantum mechanics.",
        "Describe the process of cellular respiration, including the roles of glycolysis, the Krebs cycle, and the electron transport chain.",
        "What is the difference between DNA and RNA, and what are their respective functions?",
        "Explain the concept of natural selection and how it drives evolution.",
        "What is the relationship between energy, frequency, and wavelength in electromagnetic radiation?",
        "Describe the structure and function of the cell membrane, including the fluid mosaic model.",
        
        # Computer Science - Hard
        "Explain the difference between time complexity and space complexity, and analyze the complexity of quicksort algorithm.",
        "What is the difference between a binary tree and a binary search tree, and what are their respective use cases?",
        "Explain the concept of dynamic programming and solve the classic knapsack problem using this approach.",
        "What is the difference between a compiler and an interpreter, and what are the advantages of each?",
        "Explain the concept of polymorphism in object-oriented programming with examples.",
        "What is the difference between a process and a thread, and what are the implications for concurrent programming?",
        "Explain the concept of database normalization and describe the first three normal forms.",
        "What is the difference between TCP and UDP protocols, and when would you use each?",
        "Explain the concept of machine learning and describe the difference between supervised and unsupervised learning.",
        "What is the difference between a stack overflow and a heap overflow, and how can they be prevented?",
        
        # History - Hard
        "Analyze the long-term economic and social impacts of the Industrial Revolution on European society.",
        "Compare and contrast the causes and consequences of the French Revolution and the American Revolution.",
        "Explain the significance of the Treaty of Versailles and its role in leading to World War II.",
        "Analyze the factors that contributed to the fall of the Roman Empire.",
        "Compare and contrast the political systems of ancient Athens and ancient Rome.",
        "Explain the impact of the Renaissance on European art, science, and culture.",
        "Analyze the causes and consequences of the Cold War, including the role of nuclear weapons.",
        "Compare and contrast the economic systems of capitalism and socialism, and their historical implementations.",
        "Explain the significance of the Civil Rights Movement in the United States and its impact on society.",
        "Analyze the factors that led to the rise and fall of the Byzantine Empire.",
    ]
}

def generate_training_dataset(output_file=None, num_samples_per_class=100):
    """
    Generate a comprehensive training dataset for quiz difficulty classification.
    
    Args:
        output_file: Path to save the training data JSON file
        num_samples_per_class: Number of samples to generate per difficulty class
    """
    if output_file is None:
        output_file = os.path.join(Config.MODEL_DIR, 'training_data.json')
    
    # Ensure MODEL_DIR exists
    os.makedirs(Config.MODEL_DIR, exist_ok=True)
    
    training_data = []
    
    # Use all available questions, repeating if necessary to reach num_samples_per_class
    for difficulty in ["Easy", "Medium", "Hard"]:
        questions = TRAINING_QUESTIONS[difficulty]
        num_needed = num_samples_per_class
        
        # Repeat questions if we need more samples
        while len(training_data) < num_samples_per_class * (["Easy", "Medium", "Hard"].index(difficulty) + 1):
            for question in questions:
                if len([d for d in training_data if d['difficulty'] == difficulty]) >= num_samples_per_class:
                    break
                
                training_data.append({
                    "question_text": question,
                    "difficulty": difficulty,
                    "difficulty_numeric": {"Easy": 0, "Medium": 1, "Hard": 2}[difficulty]
                })
    
    # Shuffle the data
    random.shuffle(training_data)
    
    # Save to file
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(training_data, f, indent=2, ensure_ascii=False)
    
    print(f"Generated {len(training_data)} training samples")
    print(f"Easy: {len([d for d in training_data if d['difficulty'] == 'Easy'])}")
    print(f"Medium: {len([d for d in training_data if d['difficulty'] == 'Medium'])}")
    print(f"Hard: {len([d for d in training_data if d['difficulty'] == 'Hard'])}")
    print(f"Saved to: {output_file}")
    
    return training_data

if __name__ == '__main__':
    print("Generating training data for quiz difficulty classification...")
    generate_training_dataset(num_samples_per_class=100)
    print("\nTraining data generation complete!")
    print("Next step: Run train_difficulty_classifier.py to train the model.")

