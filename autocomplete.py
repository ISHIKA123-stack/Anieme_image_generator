# autocomplete.py

def suggest_prompts(partial: str) -> list:
    """
    Given a partial input, return a list of suggested prompt completions.
    """
    suggestions = [
        "a cute anime girl with pink hair",
        "a samurai warrior in the rain",
        "a fantasy castle in the clouds",
        "a futuristic city with flying cars",
        "a dragon flying over mountains",
        "a girl in school uniform holding an umbrella",
        "a magical forest with glowing plants",
        "a ninja standing on rooftop at night",
        "a boy with fire powers in action pose",
        "a cyberpunk girl with neon lights"
    ]

    partial_lower = partial.lower()
    return [s for s in suggestions if partial_lower in s.lower()]
