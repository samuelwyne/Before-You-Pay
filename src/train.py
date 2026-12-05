from src.ml_model import train_and_save, MODEL_PATH
if __name__ == "__main__":
    train_and_save(); print(f"Saved model to {MODEL_PATH}")
