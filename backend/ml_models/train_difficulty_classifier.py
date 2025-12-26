"""
Train a machine learning model to classify quiz question difficulty.
This script uses comprehensive feature extraction and trains a Logistic Regression model.
"""
import os
import json
import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split, cross_val_score, GridSearchCV
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix, f1_score
import joblib
import re
import nltk
import sys
import os
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.tag import pos_tag

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import Config

# Download required NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt', quiet=True)

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords', quiet=True)

try:
    nltk.data.find('taggers/averaged_perceptron_tagger')
except LookupError:
    nltk.download('averaged_perceptron_tagger', quiet=True)

class DifficultyClassifierTrainer:
    """Train and evaluate a quiz difficulty classifier"""
    
    def __init__(self):
        self.vectorizer = None
        self.scaler = StandardScaler()
        self.model = None
        self.stop_words = set(stopwords.words('english'))
    
    def extract_linguistic_features(self, text):
        """Extract linguistic features from question text"""
        features = {}
        
        # Basic text statistics
        words = word_tokenize(text.lower())
        words_clean = [w for w in words if w.isalnum() and w not in self.stop_words]
        
        features['word_count'] = len(words_clean)
        features['char_count'] = len(text)
        features['avg_word_length'] = np.mean([len(w) for w in words_clean]) if words_clean else 0
        features['unique_words'] = len(set(words_clean))
        features['unique_word_ratio'] = features['unique_words'] / features['word_count'] if features['word_count'] > 0 else 0
        
        # Sentence complexity
        sentences = text.split('.')
        features['sentence_count'] = len([s for s in sentences if s.strip()])
        features['avg_sentence_length'] = features['word_count'] / features['sentence_count'] if features['sentence_count'] > 0 else 0
        
        # Part-of-speech features
        try:
            pos_tags = pos_tag(words)
            noun_count = sum(1 for _, tag in pos_tags if tag.startswith('NN'))
            verb_count = sum(1 for _, tag in pos_tags if tag.startswith('VB'))
            adj_count = sum(1 for _, tag in pos_tags if tag.startswith('JJ'))
            
            total_pos = len(pos_tags) if pos_tags else 1
            features['noun_ratio'] = noun_count / total_pos
            features['verb_ratio'] = verb_count / total_pos
            features['adj_ratio'] = adj_count / total_pos
        except:
            features['noun_ratio'] = 0
            features['verb_ratio'] = 0
            features['adj_ratio'] = 0
        
        # Complexity indicators
        features['has_question_word'] = 1 if any(word in text.lower() for word in ['what', 'why', 'how', 'when', 'where', 'which', 'who']) else 0
        features['has_math_symbol'] = 1 if bool(re.search(r'[+\-*/=<>≤≥∫∑∏√]', text)) else 0
        features['has_number'] = 1 if bool(re.search(r'\d+', text)) else 0
        features['has_capital_letter'] = 1 if bool(re.search(r'[A-Z]', text)) else 0
        features['has_punctuation'] = 1 if bool(re.search(r'[.,;:!?]', text)) else 0
        
        # Advanced complexity
        features['has_prove'] = 1 if 'prove' in text.lower() or 'proof' in text.lower() else 0
        features['has_explain'] = 1 if 'explain' in text.lower() or 'describe' in text.lower() else 0
        features['has_analyze'] = 1 if 'analyze' in text.lower() or 'analysis' in text.lower() else 0
        features['has_compare'] = 1 if 'compare' in text.lower() or 'contrast' in text.lower() else 0
        
        # Question type indicators
        features['is_definition'] = 1 if any(phrase in text.lower() for phrase in ['what is', 'what are', 'define', 'definition']) else 0
        features['is_application'] = 1 if any(phrase in text.lower() for phrase in ['calculate', 'find', 'solve', 'determine', 'compute']) else 0
        features['is_conceptual'] = 1 if any(phrase in text.lower() for phrase in ['why', 'how does', 'what causes', 'what is the relationship']) else 0
        
        return features
    
    def prepare_features(self, questions):
        """Prepare feature matrix from questions"""
        # Extract linguistic features
        linguistic_features = []
        for q in questions:
            features = self.extract_linguistic_features(q)
            linguistic_features.append(list(features.values()))
        
        linguistic_features = np.array(linguistic_features)
        
        # TF-IDF features
        if self.vectorizer is None:
            self.vectorizer = TfidfVectorizer(
                max_features=500,
                ngram_range=(1, 2),
                stop_words='english',
                min_df=2,
                max_df=0.95
            )
            tfidf_features = self.vectorizer.fit_transform(questions)
        else:
            tfidf_features = self.vectorizer.transform(questions)
        
        # Combine features
        tfidf_dense = tfidf_features.toarray()
        combined_features = np.hstack([linguistic_features, tfidf_dense])
        
        return combined_features
    
    def train(self, training_data_file=None):
        """Train the difficulty classifier"""
        if training_data_file is None:
            training_data_file = os.path.join(Config.MODEL_DIR, 'training_data.json')
        
        # Load training data
        if not os.path.exists(training_data_file):
            print(f"Training data file not found: {training_data_file}")
            print("Please run generate_training_data.py first to generate training data.")
            return False
        
        with open(training_data_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        # Extract questions and labels
        questions = [item['question_text'] for item in data]
        labels = [item['difficulty_numeric'] for item in data]
        
        print(f"Loaded {len(questions)} training samples")
        print(f"Class distribution: Easy={labels.count(0)}, Medium={labels.count(1)}, Hard={labels.count(2)}")
        
        # Prepare features
        print("Extracting features...")
        X = self.prepare_features(questions)
        y = np.array(labels)
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42, stratify=y
        )
        
        # Scale features
        X_train_scaled = self.scaler.fit_transform(X_train)
        X_test_scaled = self.scaler.transform(X_test)
        
        # Train model with hyperparameter tuning
        print("Training model...")
        param_grid = {
            'C': [0.1, 1.0, 10.0],
            'max_iter': [1000, 2000],
            'solver': ['lbfgs', 'newton-cg']  # Both support multiclass
        }
        
        base_model = LogisticRegression(random_state=42, max_iter=2000)
        grid_search = GridSearchCV(
            base_model, param_grid, cv=5, scoring='f1_weighted', n_jobs=-1, verbose=1
        )
        grid_search.fit(X_train_scaled, y_train)
        
        self.model = grid_search.best_estimator_
        
        print(f"\nBest parameters: {grid_search.best_params_}")
        print(f"Best CV score: {grid_search.best_score_:.4f}")
        
        # Evaluate on test set
        y_pred = self.model.predict(X_test_scaled)
        accuracy = accuracy_score(y_test, y_pred)
        f1 = f1_score(y_test, y_pred, average='weighted')
        
        print(f"\nTest Set Performance:")
        print(f"Accuracy: {accuracy:.4f}")
        print(f"F1 Score (weighted): {f1:.4f}")
        
        print("\nClassification Report:")
        print(classification_report(y_test, y_pred, target_names=['Easy', 'Medium', 'Hard']))
        
        print("\nConfusion Matrix:")
        print(confusion_matrix(y_test, y_pred))
        
        # Cross-validation
        print("\nPerforming cross-validation...")
        cv_scores = cross_val_score(
            self.model, X_train_scaled, y_train, cv=5, scoring='f1_weighted'
        )
        print(f"Cross-validation F1 Score: {cv_scores.mean():.4f} (+/- {cv_scores.std() * 2:.4f})")
        
        # Save model
        model_path = os.path.join(Config.MODEL_DIR, 'difficulty_classifier.pkl')
        joblib.dump((self.model, self.vectorizer, self.scaler), model_path)
        print(f"\nModel saved to: {model_path}")
        
        return True
    
    def predict(self, question_text):
        """Predict difficulty for a single question"""
        if self.model is None or self.vectorizer is None:
            return None
        
        # Prepare features
        X = self.prepare_features([question_text])
        X_scaled = self.scaler.transform(X)
        
        # Predict
        prediction = self.model.predict(X_scaled)[0]
        probabilities = self.model.predict_proba(X_scaled)[0]
        
        difficulty_map = {0: 'Easy', 1: 'Medium', 2: 'Hard'}
        return {
            'difficulty': difficulty_map[prediction],
            'confidence': float(max(probabilities)),
            'probabilities': {
                'Easy': float(probabilities[0]),
                'Medium': float(probabilities[1]),
                'Hard': float(probabilities[2])
            }
        }

if __name__ == '__main__':
    print("Training quiz difficulty classifier...")
    print("=" * 60)
    
    trainer = DifficultyClassifierTrainer()
    success = trainer.train()
    
    if success:
        print("\n" + "=" * 60)
        print("Training completed successfully!")
        print("The model is ready to use in quiz_generator.py")
        
        # Test with a few examples
        print("\nTesting with sample questions:")
        test_questions = [
            "What is 2 + 2?",
            "What is the derivative of x^2?",
            "Prove that the limit of (sin x)/x as x approaches 0 equals 1."
        ]
        
        for q in test_questions:
            result = trainer.predict(q)
            if result:
                print(f"\nQuestion: {q}")
                print(f"Predicted: {result['difficulty']} (confidence: {result['confidence']:.2f})")
    else:
        print("\nTraining failed. Please check the error messages above.")

