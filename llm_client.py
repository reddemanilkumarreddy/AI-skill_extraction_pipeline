import os
import time

# Mock mode
MOCK_MODE = True

def call_llm(prompt, model="gpt-3.5-turbo", max_retries=3, retry_delay=2):
    """
    Call the LLM with automatic retries.
    Returns the response or None if failed after retries.
    """
    if MOCK_MODE:
        # Mock response
        return {
            "technical_skills": ["Python", "SQL", "AWS"],
            "soft_skills": ["communication"],
            "tools": ["Git", "Docker"]
        }

    # Real API call
    import openai
    from dotenv import load_dotenv
    load_dotenv()
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise ValueError("OPENAI_API_KEY not found in .env")
    openai.api_key = api_key

    for attempt in range(1, max_retries + 1):
        try:
            response = openai.chat.completions.create(
                model=model,
                messages=[{"role": "user", "content": prompt}],
                temperature=0
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            print(f"Attempt {attempt} failed: {e}")
            if attempt < max_retries:
                time.sleep(retry_delay)
            else:
                print("Max retries reached. Returning None.")
                return None