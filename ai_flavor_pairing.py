from textblob import TextBlob
import random

def suggest_flavor_pairings(ingredients):
    """
    Suggest unexpected but delicious flavor pairings for the input ingredients.
    """
    # Example flavor pairing dictionary - could be replaced with AI/ML model
    pairings = {
        "chocolate": ["mint", "orange", "chili"],
        "salmon": ["dill", "lemon", "garlic"],
        "apple": ["cinnamon", "caramel", "vanilla"],
        "cheese": ["honey", "walnut", "fig"]
    }
    
    suggested_pairs = []
    for ingredient in ingredients:
        low_ing = ingredient.lower()
        if low_ing in pairings:
            suggested_pairs.append((ingredient, random.choice(pairings[low_ing])))
    return suggested_pairs

def get_mood_based_recommendation(user_text):
    """
    Use sentiment analysis on user's text input to suggest menu types:
    positive mood → light/fresh dishes,
    neutral → balanced menu,
    negative → comfort food.
    """

    sentiment_score = TextBlob(user_text).sentiment.polarity

    if sentiment_score > 0.3:
        mood = "positive"
        recommendation = "We recommend enjoying light and fresh dishes like salads and seafood today!"
    elif sentiment_score < 0:
        mood = "negative"
        recommendation = "How about some comfort food like warm soups and casseroles?"
    else:
        mood = "neutral"
        recommendation = "Balanced dishes from our current menu are a great choice."

    return mood, recommendation
