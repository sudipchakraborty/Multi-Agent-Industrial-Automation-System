class FaultDetectionAgent:

    def analyze(self, data):

        alerts = []

        temperature = data["temperature"]
        vibration = data["vibration"]
        current = data["current"]

        # Temperature fault
        if temperature > 75:
            alerts.append("🔥 OVERHEATING DETECTED")

        # Vibration fault
        if vibration > 4:
            alerts.append("⚠ HIGH VIBRATION DETECTED")

        # Current fault
        if current > 8:
            alerts.append("⚡ HIGH CURRENT DETECTED")

        # Normal state
        if len(alerts) == 0:
            alerts.append("✅ MACHINE HEALTHY")

        return alerts