import requests

# Example data for emergency alert
url="http://127.0.0.1:5000/emergency"
data = {
    "name": "Mahdiya",
    "phone": "9999999999",
    "home_address": "123 Street, City",
    "latitude": "12.9716",
    "longitude": "77.5946",
    "situation": "I am in danger. Please help immediately."
}

try:
    response = requests.post("http://127.0.0.1:5000/emergency", json=data)

    if response.status_code == 200:
        print("\n✅ Emergency alert successfully sent!")
        print("Server Response:", response.json(), "\n")
    else:
        print("\n❌ Failed to send emergency alert")
        print("Status Code:", response.status_code)
        print("Response:", response.text)
except Exception as e:
    print("\n❌ Could not connect to the server.")
    print("Error:", e)