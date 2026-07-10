import joblib
import random
from dataset import MOOD_RESPONSES

def get_response(predicted_mood):
    """
    Fetches a random suggestion and quote based on the predicted mood.
    """
    data = MOOD_RESPONSES.get(predicted_mood, MOOD_RESPONSES["default"])
    suggestion = random.choice(data["suggestions"])
    quote = random.choice(data["quotes"])
    return suggestion, quote

def main():
    """
    Main function to run the chatbot using the pre-trained machine learning model.
    """
    print("Welcome to the Motivational AI Chatbot!")
    print("I'm here to help you feel a little better.")
    
    try:
        # Load the pre-trained model and vectorizer
        trained_model = joblib.load('trained_model.joblib')
        print("Model loaded successfully. Ready to chat!")
    except FileNotFoundError:
        print("\nError: Model files not found. Please run 'python model_trainer.py' first to train and save the model.")
        return

    while True:
        user_input = input("\nHow are you feeling today? (e.g., 'I am so sad.') Type 'exit' to quit: ")

        if user_input.lower() == 'exit':
            print("Thanks for chatting! Have a great day!")
            break

        # Predict the mood based on the full sentence
        predicted_mood = trained_model.predict([user_input])[0]
        print(f"I've detected your mood is '{predicted_mood}'.")

        # Get the corresponding response
        suggestion, quote = get_response(predicted_mood)
        
        print("\nHere's a suggestion from the model:")
        print(f"-> {suggestion}")
        print("\nAnd a quote to lift your spirits:")
        print(f'"{quote}"')

# This line ensures the main function is called when the script is run.
if __name__ == "__main__":
    main()
