# Signal Detection System (Hiring Pain Detector)

This project is a modular, serverless-style Python application designed to identify hiring-related business signals from public data. It uses a rule-based extraction system to detect operational "pain" (e.g., recruiter overload, slow interview speed) to help Vikaas.ai generate contextual outreach.

## 📂 Project Structure
- `main.py`: The entry point (Serverless Handler) that triggers the workflow.
- `signals/`: Contains `hiring_pain_detector.py` (the core logic for scoring and analysis).
- `utils/`: Contains `helpers.py` (shared functions for data storage and timestamps).
- `data/`: Contains `input_samples.txt` (the semi-structured input data).
- `outputs/`: Automatically generated folder where result JSONs are stored.

## ⚙️ Requirements
- **Python 3.x**
- No external libraries required (Uses standard `json`, `os`, `re`, and `datetime`).

## 🚀 How to Run
1. Open your terminal or command prompt.
2. Navigate to the root directory: `signal_detector_assignment`.
3. Run the application:
   ```bash
   python main.py