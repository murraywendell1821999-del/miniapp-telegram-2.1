import asyncio
import httpx

async def test():
    API_KEY = "sk-or-vv-bdfe4b47e4bc0a19e7d05e9eadb116ee1fd9bc12d54d35b6d14073af62288cd5"
    ENDPOINT = "https://api.vsegpt.ru/v1/models"

    headers = {"Authorization": f"Bearer {API_KEY}"}

    async with httpx.AsyncClient(timeout=15.0) as client:
        try:
            resp = await client.get(ENDPOINT, headers=headers)
            print(f"Status: {resp.status_code}")
            data = resp.json()
            if isinstance(data, dict) and "data" in data:
                for m in data["data"][:20]:
                    print(f"  - {m.get('id', 'N/A')}")
            else:
                print(resp.text[:1000])
        except Exception as e:
            print(f"ERROR: {type(e).__name__}: {e}")

asyncio.run(test())
