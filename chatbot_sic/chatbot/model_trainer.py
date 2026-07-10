import joblib
import sys
import time
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from dataset import prepare_data

def train_and_save_model():
    """
    Trains a machine learning model on the prepared dataset and saves
    the trained model and vectorizer to files.
    """
    print("Preparing the dataset...")
    sentences, moods = prepare_data()

    # Create a pipeline that first vectorizes the text and then trains the model
    model = Pipeline([
        ('vectorizer', TfidfVectorizer(ngram_range=(1, 2))),
        ('classifier', MultinomialNB())
    ])

    print("Dataset prepared with", len(sentences), "sentences and", len(moods), "moods.")
    
    if len(sentences) != len(moods):
        print("Error: The number of sentences and moods must be consistent.")
        return
        
    print("\nTraining the machine learning model...", end="")
    sys.stdout.flush() # Forces the print to happen immediately
    
    # Simple visual indicator
    for _ in range(5):
        sys.stdout.write(".")
        sys.stdout.flush()
        time.sleep(0.5)

    model.fit(sentences, moods)
    print("\nModel training complete.")

    # Save the trained model to a file
    joblib.dump(model, 'trained_model.joblib')
    print("\nFile created successfully! The trained model is now ready.")
    print("You can find 'trained_model.joblib' in your current directory.")
    print("To run the chatbot, simply execute 'python motivational_chatbot_gui.python'.")

if __name__ == "__main__":
    train_and_save_model()
