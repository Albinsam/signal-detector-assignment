import re
from utils.helpers import get_timestamp # Import your helper here

class HiringPainDetector:
    def __init__(self):
        # Detect pain themes such as: interview speed, recruiter overload, etc. [cite: 45]
        self.pain_themes = {
            "interview_speed": ["slow process", "long time to hire", "bottleneck", "delay in interviewing"],
            "recruiter_overload": ["burnt out", "too many roles", "understaffed", "high volume", "overwhelmed"],
            "inconsistent_evaluation": ["bias", "unstructured", "standardization", "different feedback"],
            "hiring_quality": ["bad hires", "retention issues", "low quality", "not the right fit"]
        }

    def score_signal(self, text):
        """Calculates a signal score based on keyword density[cite: 33, 56]."""
        matched_keywords = []
        detected_themes = []
        score = 0

        for theme, keywords in self.pain_themes.items():
            for kw in keywords:
                if re.search(rf"\b{kw}\b", text.lower()):
                    matched_keywords.append(kw)
                    detected_themes.append(theme)
                    score += 25 

        return {
            "score": min(score, 100),
            "keywords": list(set(matched_keywords)),
            "labels": list(set(detected_themes))
        }

    def process_source(self, source_data):
        """Produces structured machine-readable outputs[cite: 10, 47]."""
        text = source_data.get("content", "")
        analysis = self.score_signal(text)

        if analysis["score"] > 0:
            return {
                "company": source_data.get("company", "Unknown"),
                "signal_type": "hiring_pain",
                "source_url": source_data.get("url", "N/A"),
                "matched_keywords": analysis["keywords"],
                "signal_score": analysis["score"],
                "detected_at": get_timestamp(), # Use the helper function here
                "labels": analysis["labels"],
                "reason": f"Detected pain themes: {', '.join(analysis['labels'])}"
            }
        return None