# Machine Learning Models for Quiz Generation

This directory contains the machine learning models and training scripts for the AI Study Pal application.

## Overview

The main ML model is a **Quiz Difficulty Classifier** that classifies quiz questions as Easy, Medium, or Hard based on linguistic and semantic features.

## Files

- `generate_training_data.py` - Generates realistic training data with 100+ questions per difficulty level
- `train_difficulty_classifier.py` - Trains the Logistic Regression model with comprehensive feature extraction
- `train_model.py` - Main script that runs the complete training pipeline
- `quiz_generator.py` - Uses the trained model to classify question difficulty

## Quick Start

### 1. Install Dependencies

Make sure you have all required packages installed:
```bash
pip install -r ../requirements.txt
```

### 2. Generate Training Data and Train Model

Run the complete training pipeline:
```bash
cd backend/ml_models
python train_model.py
```

This will:
1. Generate 100+ training samples per difficulty class (Easy, Medium, Hard)
2. Extract comprehensive features (TF-IDF, linguistic features, complexity indicators)
3. Train a Logistic Regression model with hyperparameter tuning
4. Evaluate the model and save it to `models/difficulty_classifier.pkl`

### 3. Verify Model is Working

The model will be automatically loaded by `quiz_generator.py` when the Flask app starts. You can verify it's working by checking the console output for "ML model loaded successfully".

## Model Details

### Features Extracted

1. **Text Statistics**
   - Word count, character count
   - Average word length
   - Unique word ratio

2. **Linguistic Features**
   - Part-of-speech ratios (nouns, verbs, adjectives)
   - Sentence complexity metrics

3. **Complexity Indicators**
   - Presence of question words
   - Math symbols and equations
   - Advanced verbs (prove, explain, analyze, compare)

4. **Question Type**
   - Definition questions
   - Application questions
   - Conceptual questions

5. **TF-IDF Features**
   - 500 most important n-grams (1-2 word combinations)
   - Weighted by importance across the corpus

### Model Performance

The model is trained to achieve:
- **Accuracy**: ≥ 85%
- **F1 Score**: ≥ 0.80 (weighted)
- **Cross-validation**: 5-fold CV for robust evaluation

### Training Data

The training data includes:
- **Easy**: Basic recall questions, simple calculations, definitions
- **Medium**: Application problems, multi-step thinking, analysis
- **Hard**: Proof-based questions, complex problem-solving, deep analysis

Total: 300+ labeled questions across multiple subjects (Math, Science, History, Computer Science)

## Manual Training Steps

If you want to run steps individually:

### Step 1: Generate Training Data
```bash
python generate_training_data.py
```

This creates `models/training_data.json` with labeled questions.

### Step 2: Train the Model
```bash
python train_difficulty_classifier.py
```

This trains the model and saves it to `models/difficulty_classifier.pkl`.

## Model Usage

The trained model is automatically used in `quiz_generator.py`:

```python
from ml_models.quiz_generator import quiz_generator

# Generate a quiz (model will classify difficulty automatically)
questions = quiz_generator.generate_quiz(
    topic_name="Calculus",
    course_name="Mathematics",
    difficulty_preference="Medium",
    num_questions=8
)

# Each question will have a difficulty_score (0.0-1.0)
for question in questions:
    print(f"Question: {question['question_text']}")
    print(f"Difficulty Score: {question['difficulty_score']}")
```

## Adding More Training Data

To improve the model, you can:

1. **Add more questions** to `generate_training_data.py` in the `TRAINING_QUESTIONS` dictionary
2. **Use real quiz data** from your database by modifying the training script
3. **Collect user feedback** on question difficulty and retrain

## Model Evaluation

The training script provides:
- Test set accuracy and F1 score
- Per-class precision, recall, and F1
- Confusion matrix
- 5-fold cross-validation scores

## Troubleshooting

### Model not loading?
- Make sure you've run `train_model.py` first
- Check that `models/difficulty_classifier.pkl` exists
- Verify the model directory path in `config.py`

### NLTK data missing?
The script automatically downloads required NLTK data, but if you encounter issues:
```python
import nltk
nltk.download('punkt')
nltk.download('stopwords')
nltk.download('averaged_perceptron_tagger')
```

### Low accuracy?
- Add more training data
- Check for class imbalance
- Try different hyperparameters in `train_difficulty_classifier.py`

## Future Improvements

- Collect real user feedback on question difficulty
- Use deep learning models (LSTM/Transformer) for better semantic understanding
- Add domain-specific models for different subjects
- Implement active learning to continuously improve the model

