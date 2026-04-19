import json
import os
from signals.hiring_pain_detector import HiringPainDetector
from utils.helpers import save_output

def load_input_data(filepath):
    """Handles the data ingestion requirement by reading the sample file."""
    if not os.path.exists(filepath):
        print(f"Error: {filepath} not found.")
        return []
    
    with open(filepath, 'r') as f:
        # Assuming your input_samples.txt contains a JSON list
        return json.load(f)

def run_detection_workflow():
    detector = HiringPainDetector()
    detected_signals = []

    # Ingest data from the data folder
    sample_data = load_input_data("data/input_samples.txt")

    for entry in sample_data:
        signal = detector.process_source(entry)
        if signal:
            detected_signals.append(signal)

    if detected_signals:
        save_output(detected_signals, "hiring_signals.json")
    else:
        print("No signals detected.")

if __name__ == "__main__":
    run_detection_workflow()