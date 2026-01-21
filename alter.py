import time

# Emergency alert data
emergency_data = {
    "name": "Mahdiya",
    "phone": "9999999999",
    "home_address": "123 Street, City",
    "latitude": "12.9716",
    "longitude": "77.5946",
    "situation": "I am in danger. Please help immediately."
}

# Function to simulate sending an emergency alert
def send_emergency(data):
    print("\n🚨 NEW EMERGENCY ALERT RECEIVED 🚨")
    print(f"Name: {data['name']}")
    print(f"Phone: {data['phone']}")
    print(f"Address: {data['home_address']}")
    print(f"Location: {data['latitude']}, {data['longitude']}")
    print(f"Situation: {data['situation']}")
    print(f"Time: {time.strftime('%Y-%m-%d %H:%M:%S')}")
    print("---------------------------------------------------\n")
    print("✅ Emergency alert successfully sent!\n")

# Main function
if __name__ == "__main__":
    print("🚀 Starting Emergency Alert Demo...\n")
    time.sleep(1)
    send_emergency(emergency_data)
    time.sleep(1)