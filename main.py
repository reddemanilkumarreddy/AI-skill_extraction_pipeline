from llm_client import call_llm
from utlis import clean_text
from validator import validate_skills
from logger import log_response
import csv
import json

def run_pipeline(text_input):
    cleaned = clean_text(text_input)
    response = call_llm(cleaned)

    if response is None:
        error_msg = "LLM call failed"
        print(f"Warning: {error_msg} for: {text_input}")
        log_error(cleaned, error_msg)
        response = {"technical_skills": [], "soft_skills": [], "tools": []}

    valid = validate_skills(response)
    if not valid:
        error_msg = "Validation failed"
        print(f"Warning: {error_msg} for: {text_input}")
        log_error(cleaned, error_msg)

    log_response(cleaned, response, valid=valid)
    return response

def process_batch(input_file="input.txt", output_csv="output.csv", output_json="output.json"):
    results = []
    with open(input_file, "r") as f:
        lines = f.readlines()

    for line in lines:
        line = line.strip()
        if not line:
            continue
        result = run_pipeline(line)
        results.append({"input_text": line, **result})

    # Write to CSV
    csv_keys = ["input_text", "technical_skills", "soft_skills", "tools"]
    with open(output_csv, "w", newline="") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=csv_keys)
        writer.writeheader()
        for row in results:
            writer.writerow(row)
    print(f"CSV output saved to {output_csv}")

    # Write to JSON
    with open(output_json, "w") as jsonfile:
        json.dump(results, jsonfile, indent=2)
    print(f"JSON output saved to {output_json}")

if __name__ == "__main__":
    process_batch()