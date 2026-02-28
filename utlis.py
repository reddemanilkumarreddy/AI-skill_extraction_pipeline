import re

# Optional: stopwords list for cleaning
STOPWORDS = {"the", "and", "with", "in", "for", "a", "an", "of", "on"}

def clean_text(text):
    """
    Advanced preprocessing:
    - Remove extra spaces
    - Remove unwanted punctuation
    - Keep meaningful symbols (+, .)
    - Lowercase
    - Optionally remove stopwords
    """
    text = text.strip()
    # Keep letters, numbers, basic punctuation, + and .
    text = re.sub(r'[^\w\s+.]', '', text)
    text = re.sub(r'\s+', ' ', text)
    text = text.lower()

    # Remove stopwords
    words = text.split()
    filtered_words = [w for w in words if w not in STOPWORDS]
    return " ".join(filtered_words)