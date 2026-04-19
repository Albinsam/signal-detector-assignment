import json
import os
from datetime import datetime

def save_output(data, filename="hiring_signals.json"):
    """
    Saves the detected signal data into a structured JSON file[cite: 24, 47].
    This creates the 'outputs' folder if it doesn't exist.
    """
    os.makedirs('outputs', exist_ok=True)
    filepath = os.path.join('outputs', filename)
    
    with open(filepath, 'w') as f:
        json.dump(data, f, indent=4)
    
    print(f"Success! {filename} has been created in the outputs/ directory.")

def get_timestamp():
    """Generates a standard timestamp for the 'detected_at' field[cite: 34]."""
    return datetime.now().isoformat()