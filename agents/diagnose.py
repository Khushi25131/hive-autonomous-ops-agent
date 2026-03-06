import random


class DiagnosisAgent:

    def __init__(self):
        self.base_causes = [
            "Configuration error",
            "External API failure",
            "User behavior shift",
            "System overload"
        ]

    # Adjust probabilities depending on event type
    def adjust_weights_by_event(self, anomaly):

        weights = {
            "Configuration error": 0.25,
            "External API failure": 0.25,
            "User behavior shift": 0.25,
            "System overload": 0.25
        }

        event_name = anomaly["event"].lower()

        # Email systems usually depend on external APIs
        if "email" in event_name:
            weights["External API failure"] += 0.20
            weights["User behavior shift"] += 0.10

        # Payment systems often fail due to config or overload
        if "payment" in event_name:
            weights["Configuration error"] += 0.20
            weights["System overload"] += 0.10

        return weights

    def diagnose(self, anomaly):

        weights = self.adjust_weights_by_event(anomaly)

        scores = {}

        # Generate confidence scores using weighted randomness
        for cause in self.base_causes:
            base_score = random.uniform(0.3, 0.7)
            weighted_score = base_score + weights[cause]
            scores[cause] = round(min(weighted_score, 0.95), 2)

        # Sort causes by confidence
        sorted_hypotheses = sorted(
            scores.items(),
            key=lambda x: x[1],
            reverse=True
        )

        return {
            "event": anomaly["event"],
            "top_cause": sorted_hypotheses[0][0],
            "confidence": sorted_hypotheses[0][1],
            "all_hypotheses": sorted_hypotheses
        }