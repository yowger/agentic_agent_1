import httpx

url = "http://127.0.0.1:8000/chat/stream"
headers = {"Content-Type": "application/json"}
payload = {"question": "How much protein is in 100 grams of chicken breast?"}

with httpx.Client(timeout=None) as client:
    with client.stream("POST", url, headers=headers, json=payload) as response:
        response.raise_for_status()
        for chunk in response.iter_text():
            print(chunk, end="", flush=True)
