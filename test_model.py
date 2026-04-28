import asyncio
import httpx

async def test():
    API_KEY = "sk-or-vv-bdfe4b47e4bc0a19e7d05e9eadb116ee1fd9bc12d54d35b6d14073af62288cd5"
    ENDPOINT = "https://api.vsegpt.ru/v1/chat/completions"
    headers = {"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}
    payload = {"model": "meta-llama/llama-3.1-70b-instruct", "messages": [{"role": "user", "content": "Привет!"}], "temperature": 0.8}

    async with httpx.AsyncClient(timeout=30.0) as client:
        resp = await client.post(ENDPOINT, json=payload, headers=headers)
        print(f"Status: {resp.status_code}")
        print(f"Response: {resp.text[:300]}")

asyncio.run(test())
