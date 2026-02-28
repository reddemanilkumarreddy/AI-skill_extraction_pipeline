import json
from datetime import datetime

LOG_FILE = "pipeline_log.json"
ERROR_FILE = "pipeline_errors.json"

def log_response(prompt, response, valid=True):
    """Logs prompt, response, validation status with timestamp"""
    entry = {
        "timestamp": datetime.now().isoformat(),
        "prompt": prompt,
        "response": response,
        "valid": valid
    }
    try:
        with open(LOG_FILE, "a") as f:
            f.write(json.dumps(entry) + "\n")
    except Exception as e:
        print(f"Logging error: {e}")

def log_error(prompt, error_message):
    """Logs failed LLM calls or validation errors"""
    entry = {
        "timestamp": datetime.now().isoformat(),
        "prompt": prompt,
        "error": error_message
    }
    try:
        with open(ERROR_FILE, "a") as f:
            f.write(json.dumps(entry) + "\n")
    except Exception as e:
        print(f"Error logging error: {e}")