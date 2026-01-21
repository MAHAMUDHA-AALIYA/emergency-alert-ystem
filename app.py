from flask import Flask, request, jsonify
from datetime import datetime
import sys

app = Flask(__name__)
emergency_logs = []

@app.route('/emergency', methods=['POST'])
def emergency_alert():
    data = request.json
    required_fields = ["name", "phone", "home_address", "latitude", "longitude", "situation"]
    
    # Validate
    for field in required_fields:
        if field not in data:
            return jsonify({"status": "error", "message": f"Missing: {field}"}), 400

    # Add timestamp
    timestamp = datetime.utcnow().isoformat()
    data["timestamp"] = timestamp
    emergency_logs.append(data)

    # Print to terminal immediately
    print("\n🚨 NEW EMERGENCY ALERT RECEIVED 🚨", flush=True, file=sys.stdout)
    print(f"Name: {data.get('name')}", flush=True, file=sys.stdout)
    print(f"Phone: {data.get('phone')}", flush=True, file=sys.stdout)
    print(f"Address: {data.get('home_address')}", flush=True, file=sys.stdout)
    print(f"Location: {data.get('latitude')}, {data.get('longitude')}", flush=True, file=sys.stdout)
    print(f"Situation: {data.get('situation')}", flush=True, file=sys.stdout)
    print(f"Time: {timestamp}", flush=True, file=sys.stdout)
    print("---------------------------------------------------\n", flush=True, file=sys.stdout)

    return jsonify({"status": "success", "message": "Emergency alert sent."}), 200

@app.route('/logs', methods=['GET'])
def get_logs():
    return jsonify(emergency_logs), 200

if __name__ == "__main__":
    # Run Flask in non-debug mode for clean terminal output
    app.run(host="0.0.0.0", port=5000)