import os
import json
import urllib.request
from dotenv import load_dotenv

load_dotenv()


def call_with_sdk():
    try:
        import anthropic
    except ImportError:
        print("Install the SDK: pip install anthropic")
        return
    
    client = anthropic.Anthropic()
    response = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=256,
        messages=[{"role": "user", "content": "What is a neural network in one sentence?"}]
    )
    print(f"SDK response: {response.content[0].text}")
    print(f"Tokens used: {response.usage.input_tokens} in, {response.usage.output_tokens} out")
    
def call_raw_http():
    api_key = os.environ.get("OPENAI_API_KEY")
    print(f"api_key: {api_key}")
    if not api_key:
        print("Set OPENAI_API_KEY environment variable first")
        return
    
    url = "https://api.openai.com"
    headers = {
        "Content-Type": "application/json",
        "Authorization": "Bearer $api_key",
    }
    body = json.dumps({
        "model": "gpt-4o-mini",
        "messages": [{"role": "user", "content": "Hello!"}]
    }).encode()
    
    req = urllib.request.Request(url, data=body, headers=headers, method="POST")
    with urllib.request.urlopen(req) as resp:
        result = json.loads(resp.read())
        print(f"Raw HTTP response: {result['content'][0]['text']}")
        print(f"Tokens used: {result['usage']['input_tokens']} in, {result['usage']['output_tokens']} out")
        

if __name__ == "__main__":
    print("=== API Calls ===\n")
    # print("1. Using the SDK:")
    # call_with_sdk()
    print("\n2. Using raw HTTP:")
    call_raw_http()