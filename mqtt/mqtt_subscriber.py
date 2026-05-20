import paho.mqtt.client as mqtt
import json
from agents.fault_agent import FaultDetectionAgent
from utils.shared_data import latest_data

BROKER = "localhost"
PORT = 1883
TOPIC = "factory/machine1/data"

# Called when connected
def on_connect(client, userdata, flags, rc):
    print(f"Connected with result code {rc}")
    client.subscribe(TOPIC)
    print(f"Subscribed to: {TOPIC}")

# Called when message received
def on_message(client, userdata, msg):
    try:
        payload = msg.payload.decode()
        data = json.loads(payload)

        print("\n===== SENSOR DATA RECEIVED =====")
        print(f"Machine ID   : {data['machine_id']}")
        print(f"Temperature  : {data['temperature']} °C")
        print(f"Vibration    : {data['vibration']}")
        print(f"Current      : {data['current']} A")
        print(f"Status       : {data['status']}")
        print("================================")

        print("================================")
        # AI Agent Analysis
        alerts = fault_agent.analyze(data)
        print("\n===== AI FAULT ANALYSIS =====")
        for alert in alerts:
            print(alert)
        print("=============================")

        latest_data["machine_id"] = data["machine_id"]
        latest_data["temperature"] = data["temperature"]
        latest_data["vibration"] = data["vibration"]
        latest_data["current"] = data["current"]
        latest_data["status"] = data["status"]
        latest_data["alerts"] = alerts


    except Exception as e:
        print("Error:", e)

# MQTT Client
# client = mqtt.Client()
client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION1)
fault_agent = FaultDetectionAgent()

client.on_connect = on_connect
client.on_message = on_message

print("Connecting to MQTT broker...")

client.connect(BROKER, PORT, 60)

client.loop_forever()