"""
Main script to generate training data and train the ML model.
Run this script to set up the complete ML pipeline.
"""
import os
import sys

# Add parent directory to path for imports
parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, parent_dir)

from config import Config
from ml_models.generate_training_data import generate_training_dataset
from ml_models.train_difficulty_classifier import DifficultyClassifierTrainer

def main():
    """Main training pipeline"""
    print("=" * 70)
    print("Quiz Difficulty Classifier - Training Pipeline")
    print("=" * 70)
    
    # Ensure model directory exists
    os.makedirs(Config.MODEL_DIR, exist_ok=True)
    
    # Step 1: Generate training data
    print("\n[Step 1/2] Generating training data...")
    print("-" * 70)
    try:
        training_data = generate_training_dataset(num_samples_per_class=100)
        print("[OK] Training data generated successfully")
    except Exception as e:
        print(f"[ERROR] Error generating training data: {e}")
        return False
    
    # Step 2: Train the model
    print("\n[Step 2/2] Training the model...")
    print("-" * 70)
    try:
        trainer = DifficultyClassifierTrainer()
        success = trainer.train()
        
        if success:
            print("[OK] Model training completed successfully")
            print("\n" + "=" * 70)
            print("Training pipeline completed!")
            print("The model is now ready to use in quiz_generator.py")
            print("=" * 70)
            return True
        else:
            print("[ERROR] Model training failed")
            return False
    except Exception as e:
        print(f"[ERROR] Error training model: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == '__main__':
    success = main()
    sys.exit(0 if success else 1)

