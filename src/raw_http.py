from httpx import Response
import os  
import json
from dotenv import load_dotenv
import httpx

load_dotenv()   # python read the env file here
api_key = os.getenv("GEMINI_API_KEY")
if not api_key: raise ValueError("Api Key Not Found")

url = "https://generativelanguage.googleapis.com/v1beta/interactions"

headers= {
    "x-goog-api-key": api_key
}

payload = {
    "model": "gemini-3.8-flash",
    "input": "Explain how TCP congestion control works in two sentences."
}

response = httpx.post(url,headers = headers, json=payload, timeout=30.0)
print(response.status_code)  # to check if it failed or succeeded
data = response.json()
print(json.dumps(data , indent=2))

for step in data["steps"]:
    if step.get("type") == "model_output":
        for item in step["content"]:
            if item.get("type") == "text":
                print(item["text"])

usage = data["usage"]
print(usage["total_input_tokens"])
print(usage["total_output_tokens"])