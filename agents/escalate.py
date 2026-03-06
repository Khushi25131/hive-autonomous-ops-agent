class EscalationAgent:
    def escalate(self, recovery_result):
        if not recovery_result["success"] or recovery_result["confidence"] < 0.6:
            return {
                "status": "Escalated",
                "message": f"Issue with {recovery_result['event']} requires human review."
            }
        return {"status": "Resolved"}