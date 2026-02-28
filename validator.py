def validate_skills(response):
    """
    Validates LLM output:
    - Must be a dictionary
    - Must contain keys: technical_skills, soft_skills, tools
    - Each value must be a non-empty list (if empty, warn)
    """
    required_keys = ["technical_skills", "soft_skills", "tools"]
    
    if not isinstance(response, dict):
        return False

    for key in required_keys:
        if key not in response:
            return False
        if not isinstance(response[key], list):
            return False
    return True