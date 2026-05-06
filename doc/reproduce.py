import requests

url = "https://google.com/test.txt#test"
response = requests.get(url)

if response.status_code != 200:
    print(f"Error: {response.status_code} - {response.reason} for url: {url}")
else:
    print("Anchor 'test' not found")
