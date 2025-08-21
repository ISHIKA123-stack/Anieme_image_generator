# suggestions.py

# List of common anime-style prompt phrases
PROMPT_SUGGESTIONS = [
    "a cute anime girl",
    "a samurai warrior in futuristic armor",
    "cyberpunk anime boy with neon lights",
    "anime girl with long pink hair",
    "an anime catgirl in a magical forest",
    "mysterious ninja in moonlight",
    "romantic anime couple under cherry blossom",
    "sci-fi anime landscape with spaceship",
    "anime wizard casting a fire spell",
    "a kawaii anime girl with headphones",
    "a dreamy anime boy with blue eyes",
    "fantasy anime castle in the clouds",
    "anime-style schoolgirl with umbrella",
    "a dragon flying over an anime village",
    "anime girl holding a glowing sword",
    "a cool anime character with a robotic arm",
]

def get_all_suggestions():
    """
    Returns the full list of prompt suggestions.
    """
    return PROMPT_SUGGESTIONS

def get_filtered_suggestions(query: str, max_results: int = 5) -> list:
    """
    Filter suggestions based on the user's input query.
    Returns a list of up to `max_results` matching prompt suggestions.
    """
    query = query.lower()
    filtered = [prompt for prompt in PROMPT_SUGGESTIONS if query in prompt.lower()]
    return filtered[:max_results]
