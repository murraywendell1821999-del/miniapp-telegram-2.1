import asyncio
import httpx

async def test():
    API_KEY = "sk-or-vv-bdfe4b47e4bc0a19e7d05e9eadb116ee1fd9bc12d54d35b6d14073af62288cd5"
    ENDPOINT = "https://api.vsegpt.ru/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
    }
    payload = {
        "model": "llama-3-70b",
        "messages": [{"role": "user", "content": "hello"}],
        "temperature": 0.8,
        "presence_penalty": 0.6,
    }

    async with httpx.AsyncClient(timeout=30.0) as client:
        try:
            resp = await client.post(ENDPOINT, json=payload, headers=headers)
            print(f"Status: {resp.status_code}")
            print(f"Response: {resp.text[:500]}")
        except httpx.HTTPStatusError as e:
            print(f"HTTPStatusError: status={e.response.status_code}")
            print(f"Response: {e.response.text[:500]}")
        except httpx.TimeoutException:
            print("ERROR: Timeout")
        except httpx.HTTPError as e:
            print(f"HTTPError: {type(e).__name__}: {e}")
        except Exception as e:
            print(f"ERROR: {type(e).__name__}: {e}")

asyncio.run(test())
