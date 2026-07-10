# This file contains the chatbot's data, including the training sentences
# and the responses for each mood.

# Our repository of suggestions and quotes, linked to the mood labels.
MOOD_RESPONSES = {
    "sad": {
        "suggestions": ["Listen to some of your favorite music.", "Go for a walk outside to get some fresh air.", "Talk to a friend about how you're feeling.", "Take some time for yourself to rest and recharge.", "Watch a comforting movie or TV show."],
        "quotes": ["The sun always shines brightest after the rain.", "Every day may not be good, but there is something good in every day.", "This too shall pass.", "Healing is not linear; it is a journey with many steps forward and backward.", "It's okay to not be okay. The important thing is to keep going."]
    },
    "anxious": {
        "suggestions": ["Practice deep breathing exercises for a few minutes.", "Try a short meditation to calm your mind.", "Write down your worries in a journal.", "Focus on what you can control, and let go of what you can't.", "Listen to a calming podcast or audiobook."],
        "quotes": ["Worrying does not empty tomorrow of its troubles; it empties today of its strength.", "You are not your thoughts, you are the observer of your thoughts.", "Courage is not the absence of fear, but the triumph over it.", "Anxiety is a small price to pay for the privilege of a creative and imaginative mind.", "Breathe. Let go. And remind yourself that this very moment is the only one you have for sure."]
    },
    "tired": {
        "suggestions": ["Take a short break and close your eyes for five minutes.", "Drink a glass of water and stretch your body.", "Take a hot bath or shower to relax.", "Prioritize getting a good night's sleep tonight.", "Try a quick power nap if you can."],
        "quotes": ["Rest is not idleness, and to lie sometimes on the grass under trees is by no means a waste of time.", "Your body and mind need rest to perform their best. Be kind to yourself.", "A little rest is all you need to recharge.", "Resting is not laziness, it is a form of self-care.", "Burnout is not a badge of honor."]
    },
    "happy": {
        "suggestions": ["Share your positive energy with someone else today.", "Celebrate this moment and be proud of your accomplishments.", "Do something you love to continue the positive momentum.", "Document this feeling in a gratitude journal.", "Try a random act of kindness for someone."],
        "quotes": ["Happiness is not something ready made. It comes from your own actions.", "The best way to cheer yourself is to cheer somebody else up.", "The only way to find true happiness is to risk being completely exposed.", "The secret to happiness is freedom, and the secret to freedom is courage.", "Happiness is a warm puppy."]
    },
    "bored": {
        "suggestions": ["Learn a new skill online.", "Read a book on a topic you're curious about.", "Explore a new podcast or documentary.", "Start a creative project like drawing or writing.", "Call a friend you haven't talked to in a while."],
        "quotes": ["The only way to escape the boredom is to create something.", "Boredom is just a restless mind. Give it something to do.", "The greatest remedy for boredom is curiosity.", "There are no uninteresting things, only uninterested people.", "Boredom is a state of mind, not a condition of reality."]
    },
    "lonely": {
        "suggestions": ["Reach out to a friend or family member for a video call.", "Join an online community or group with a shared interest.", "Volunteer for a cause you care about.", "Go to a public place, like a cafe or library, and just be around people.", "Connect with an old friend on social media."],
        "quotes": ["The sun is alone, but it still shines.", "We are all lonely until we learn how to be alone.", "The best way to feel connected is to connect with others.", "Loneliness is the poverty of self; solitude is the richness of self.", "It's not about how many people you know, but about who you can count on."]
    },
    "default": {
        "suggestions": ["Try exploring a new hobby or creative outlet.", "Think about a goal you have and take one small step toward it.", "Remember to be kind to yourself.", "Drink a glass of water and stretch.", "Take a moment to write down three things you are grateful for."],
        "quotes": ["The journey of a thousand miles begins with a single step.", "The only way to do great work is to love what you do.", "The only limit to our realization of tomorrow will be our doubts of today.", "Believe you can and you're halfway there.", "Change your thoughts and you change your world."]
    }
}

def prepare_data():
    """
    Prepares a dataset of example sentences and their associated moods.
    This simulates the real-world data collection step for training.
    """
    sentences = [
        # Sadness examples (29 sentences)
        "I'm feeling really sad today.", "Today is a bad day.", "I'm so unhappy.", "I feel terrible.", "I'm down in the dumps.",
        "I am so sad.", "I feel so down.", "This has been a really hard week.", "I'm just not in a good mood.",
        "Nothing is going right.", "I feel like crying.", "My heart hurts.", "I have no energy.",
        "This is the worst feeling.", "I wish I could feel better.", "I'm so depressed today.", "I feel like a failure.",
        "I'm feeling heartbroken.", "I can't seem to find joy.", "I feel so empty.",
        "I'm feeling hopeless.", "I am miserable.", "This is the lowest I have felt.", "I'm in a dark place right now.",
        "Everything feels wrong.", "I can't stop thinking about all my problems.", "I miss feeling happy.",
        "I just want to be left alone.", "I feel like giving up.",
        
        # Anxiety/Stress examples (22 sentences)
        "I feel so anxious.", "I'm worried about the future.", "Feeling stressed and overwhelmed.", "This is making me nervous.",
        "I have a lot of pressure at work.", "I'm so stressed out.", "My mind is racing.", "I can't stop worrying.",
        "I feel overwhelmed with everything.", "I have too much to do.", "I'm panicking a little.", "My thoughts are spiraling.",
        "I'm so nervous about this.", "I'm worried about my health.", "I can't seem to relax.", "I have so many deadlines.",
        "I'm on edge all the time.", "This situation is giving me a lot of stress.", "I'm feeling very tense.",
        "I have a constant feeling of dread.", "I'm freaking out.", "I can't think straight.",
        
        # Tiredness examples (10 sentences)
        "I'm just so tired.", "I need a break. I'm drained.", "I can't wait to sleep, I'm exhausted.",
        "I'm feeling sleepy.", "I've had a long day.", "I have no more energy to give.", "I'm so worn out.",
        "I'm running on empty.", "I feel completely wiped out.", "I'm struggling to stay awake.",
        
        # Happiness examples (29 sentences)
        "Everything is going well, I'm happy.", "I had a great day today.", "I feel good.", "I am joyful.",
        "I'm so happy right now.", "I feel fantastic.", "Life is good.", "This is a great day!",
        "I'm feeling a sense of fulfillment.", "I'm on top of the world!", "I feel so full of joy.",
        "I'm feeling fantastic.", "I've had a wonderful time.", "I'm very pleased.", "This is just perfect!",
        "I'm feeling wonderful today.", "I'm in a great mood!", "I'm full of energy and cheer.",
        "What a beautiful day!", "I'm so excited about this.", "I'm thrilled with the results.",
        "Feeling blessed and grateful.", "Everything is going my way.", "This is awesome!",
        "I feel so alive today.", "I'm smiling all day.", "This is the best day ever.",
        "I am so glad to be here.", "I feel so much peace.", "I'm just happy to be alive."
        
        # Boredom examples (10 sentences)
        "I'm bored, what should I do?", "Nothing to do, I'm so bored.", "This is boring.", "I have nothing to do.",
        "I'm incredibly bored.", "I'm so tired of doing the same thing.", "I'm looking for something to do.",
        "I feel so restless.", "I have too much free time.", "This is getting repetitive.",
        
        # Loneliness examples (10 sentences)
        "I feel lonely.", "I am alone.", "I don't have anyone to talk to.", "I feel so isolated.", "Nobody understands me.",
        "I'm feeling so alone.", "I wish I had someone to talk to.", "I feel disconnected.", "I am by myself.",
        "It's just me and my thoughts."
    ]
    
    moods = [
        # Sadness labels (29 moods)
        "sad", "sad", "sad", "sad", "sad", "sad", "sad", "sad", "sad", "sad", "sad", "sad", "sad", "sad", "sad", "sad", "sad",
        "sad", "sad", "sad", "sad", "sad", "sad", "sad", "sad", "sad", "sad", "sad", "sad",
        
        # Anxiety/Stress labels (22 moods)
        "anxious", "anxious", "anxious", "anxious", "anxious", "anxious", "anxious", "anxious", "anxious", "anxious", "anxious", "anxious",
        "anxious", "anxious", "anxious", "anxious", "anxious", "anxious", "anxious", "anxious", "anxious", "anxious",
        
        # Tiredness labels (10 moods)
        "tired", "tired", "tired", "tired", "tired", "tired", "tired", "tired", "tired", "tired",
        
        # Happiness labels (29 moods)
        "happy", "happy", "happy", "happy", "happy", "happy", "happy", "happy", "happy", "happy", "happy", "happy", "happy", "happy", "happy",
        "happy", "happy", "happy", "happy", "happy", "happy", "happy", "happy", "happy", "happy", "happy", "happy", "happy", "happy",
        
        # Boredom labels (10 moods)
        "bored", "bored", "bored", "bored", "bored", "bored", "bored", "bored", "bored", "bored",
        
        # Loneliness labels (10 moods)
        "lonely", "lonely", "lonely", "lonely", "lonely", "lonely", "lonely", "lonely", "lonely", "lonely"
    ]
    return sentences, moods
