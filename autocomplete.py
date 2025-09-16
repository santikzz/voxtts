from words import ALL_WORDS

def get_suggestions(text, max_suggestions=5):
    if not text:
        return []
    
    text_lower = text.lower()
    matches = [word for word in ALL_WORDS if word.startswith(text_lower)]
    return matches[:max_suggestions]

def get_exact_match(text):
    return text.lower() in ALL_WORDS