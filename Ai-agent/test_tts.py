import requests

# API endpoint
url = "http://127.0.0.1:8000/api/text-to-speech"

# JSON payload
payload = {
    "text": "Hello Nikhil, this is a test of Text to Speech."
}

# Send POST request
response = requests.post(url, json=payload)

if response.status_code == 200:
    with open("output.mp3", "wb") as f:
        f.write(response.content)
    print("TTS audio saved as output.mp3")
else:
    print("Error:", response.status_code, response.json())
