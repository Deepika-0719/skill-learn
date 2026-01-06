import requests

# Backend URL for submitting answers
url = "http://127.0.0.1:5000/submit"

# Your answers to the MCQs in order
data = {
    "answers": ["5", "def", ".py"]  # replace these with your selected answers
}

# Send POST request
response = requests.post(url, json=data)

# Print response from server
print("Response from server:", response.json())
