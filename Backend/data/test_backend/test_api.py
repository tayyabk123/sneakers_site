import requests


payload = {
    "brand": "Nike",
    "budget": "200_plus",
    "gender": "Women",
    "popular": "yes"
}

response = requests.post("http://127.0.0.1:5000/recommend", json=payload)

print("status:", response.status_code)
print("text:", response.text)


