import requests

response = requests.get('http://localhost:3000/health')
print(response.json())

