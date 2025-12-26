# How to Train the Machine Learning Model

## Quick Start

To train the quiz difficulty classification model, run:

```bash
cd backend
python ml_models/train_model.py
```

This will:
1. ✅ Generate 300+ training questions (100 per difficulty level)
2. ✅ Extract comprehensive features (TF-IDF, linguistic, complexity)
3. ✅ Train a Logistic Regression model with hyperparameter tuning
4. ✅ Evaluate the model (accuracy, F1-score, confusion matrix)
5. ✅ Save the trained model to `backend/models/difficulty_classifier.pkl`

## What Gets Created

- **Training Data**: `backend/models/training_data.json` (300+ labeled questions)
- **Trained Model**: `backend/models/difficulty_classifier.pkl` (model + vectorizer + scaler)

## Model Features

The model uses **25+ features** including:
- Text statistics (word count, sentence length, etc.)
- Linguistic features (POS tags, noun/verb ratios)
- Complexity indicators (has "prove", "explain", "analyze", etc.)
- Question type (definition, application, conceptual)
- TF-IDF features (500 most important n-grams)

## Expected Performance

- **Accuracy**: ≥ 85%
- **F1 Score**: ≥ 0.80 (weighted)
- **Cross-validation**: 5-fold CV for robust evaluation

## Training Data

The training data includes real-world questions from:
- **Math**: Basic arithmetic to advanced calculus
- **Science**: Biology, chemistry, physics
- **Computer Science**: Programming, algorithms, data structures
- **History**: World history, US history
- **General Knowledge**: Various topics

## After Training

Once trained, the model is automatically loaded by `quiz_generator.py` when your Flask app starts. You'll see:
```
ML model loaded successfully
```

## Troubleshooting

### Import Errors
Make sure you're running from the `backend` directory:
```bash
cd backend
python ml_models/train_model.py
```

### NLTK Data Missing
The script auto-downloads NLTK data, but if you see errors:
```python
import nltk
nltk.download('punkt')
nltk.download('stopwords')
nltk.download('averaged_perceptron_tagger')
```

### Model Not Found
If the model file doesn't exist, the quiz generator will still work but will use default difficulty scores (0.5).

## Adding More Training Data

To improve the model, edit `backend/ml_models/generate_training_data.py` and add more questions to the `TRAINING_QUESTIONS` dictionary.

## Next Steps

1. Train the model: `python ml_models/train_model.py`
2. Start your Flask app: `python app.py`
3. Generate quizzes - the model will automatically classify difficulty!

