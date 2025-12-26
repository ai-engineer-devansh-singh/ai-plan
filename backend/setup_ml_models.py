"""
Script to set up ML models directory and download required data.
Run this before starting the application for the first time.
"""
import os
from config import Config

def setup_ml_models():
    """Create ML models directory structure"""
    model_dir = Config.MODEL_DIR
    
    # Create directory if it doesn't exist
    os.makedirs(model_dir, exist_ok=True)
    
    print(f"Created ML models directory: {model_dir}")
    print("\nNext steps:")
    print("1. Download GloVe embeddings from: https://nlp.stanford.edu/projects/glove/")
    print("2. Place glove.6B.100d.txt in:", model_dir)
    print("3. Train models using the training scripts (to be implemented)")
    print("\nNote: The application will work without pre-trained models, but with limited functionality.")

if __name__ == '__main__':
    setup_ml_models()

