import json
from signals.hiring_pain_detector import HiringPainDetector
from utils.helpers import save_output

def handler(event, context=None):
    """
    This is the Entry Point (Serverless Handler).
    'event' would normally be the data coming from an API call or a file upload.
    """
    print("Function triggered. Processing signals...")
    
    # In serverless, we often get data directly from the 'event'
    # but for this local task, we read our input file
    try:
        with open("data/input_samples.txt", "r") as f:
            sample_data = json.load(f)
    except FileNotFoundError:
        return {"status": "error", "message": "Input data not found"}

    detector = HiringPainDetector()
    detected_signals = []

    for entry in sample_data:
        signal = detector.process_source(entry)
        if signal:
            detected_signals.append(signal)

    if detected_signals:
        save_output(detected_signals, "hiring_signals.json")
        return {"status": "success", "signals_found": len(detected_signals)}
    
    return {"status": "no_signals", "message": "Processed but found nothing"}

if __name__ == "__main__":
    # Simulate a serverless trigger locally
    result = handler(event={})
    print(result)