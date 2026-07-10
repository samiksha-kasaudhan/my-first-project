import tkinter as tk
from tkinter import ttk
import joblib
import random
from dataset import MOOD_RESPONSES

class ChatbotApp(tk.Tk):
    """
    The main class for the Motivational Chatbot GUI application.
    """
    def __init__(self):
        super().__init__()

        self.title("Motivational Chatbot")
        self.geometry("600x400")
        self.style = ttk.Style(self)
        self.style.theme_use("clam")
        
        # Load the trained model
        try:
            self.trained_model = joblib.load('trained_model.joblib')
        except FileNotFoundError:
            self.show_error_message("Error: Model file 'trained_model.joblib' not found. Please run 'model_trainer.py' first.")
            return
        
        self.create_widgets()
        
    def create_widgets(self):
        """
        Creates and places all the GUI widgets.
        """
        # Main frame for padding and layout
        main_frame = ttk.Frame(self, padding="20 20 20 20")
        main_frame.pack(fill=tk.BOTH, expand=True)

        # Title Label
        title_label = ttk.Label(main_frame, text="How are you feeling today?", font=("Helvetica", 16, "bold"))
        title_label.pack(pady=(0, 20))

        # Input field
        self.input_entry = ttk.Entry(main_frame, width=50, font=("Helvetica", 12))
        self.input_entry.pack(pady=(0, 10), ipady=5)
        self.input_entry.bind("<Return>", self.get_response)

        # Chat button
        chat_button = ttk.Button(main_frame, text="Get Motivated", command=self.get_response)
        chat_button.pack(pady=(0, 20))

        # Response frame
        response_frame = ttk.Frame(main_frame, padding="10 10 10 10", relief="solid", borderwidth=1)
        response_frame.pack(fill=tk.BOTH, expand=True)
        
        # Mood and Response Labels
        self.mood_label = ttk.Label(response_frame, text="", font=("Helvetica", 12, "italic"))
        self.mood_label.pack(pady=(0, 5))
        
        self.suggestion_label = ttk.Label(response_frame, text="", wraplength=500, font=("Helvetica", 12))
        self.suggestion_label.pack(pady=(5, 5))
        
        self.quote_label = ttk.Label(response_frame, text="", wraplength=500, font=("Helvetica", 12))
        self.quote_label.pack(pady=(5, 5))
        
    def get_response(self, event=None):
        """
        Handles the user input, predicts the mood, and updates the GUI.
        """
        user_input = self.input_entry.get()
        if not user_input:
            self.mood_label.config(text="")
            self.suggestion_label.config(text="Please enter how you are feeling.")
            self.quote_label.config(text="")
            return

        # Predict the mood
        predicted_mood = self.trained_model.predict([user_input])[0]
        
        # Get a random suggestion and quote
        response_data = MOOD_RESPONSES.get(predicted_mood, MOOD_RESPONSES["default"])
        suggestion = random.choice(response_data["suggestions"])
        quote = random.choice(response_data["quotes"])

        # Update the labels with the response
        self.mood_label.config(text=f"I've detected your mood is '{predicted_mood}'.")
        self.suggestion_label.config(text=f"Here's a suggestion from the model:\n-> {suggestion}")
        self.quote_label.config(text=f"And a quote to lift your spirits:\n\"{quote}\"")

    def show_error_message(self, message):
        """
        Displays an error message in the main window.
        """
        error_label = ttk.Label(self, text=message, foreground="red", font=("Helvetica", 12, "bold"), wraplength=500)
        error_label.pack(pady=20)
        
if __name__ == "__main__":
    app = ChatbotApp()
    app.mainloop()
