<<<<<<< HEAD
import httpx
import os
from bot.config import OPENROUTER_API_KEY

BASE_URL = "https://openrouter.ai/api/v1/chat/completions"

async def call_llm(prompt: str, model: str = "gpt-4o-mini"):
    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": model,
        "messages": [{"role": "user", "content": prompt}]
    }

    async with httpx.AsyncClient() as client:
        response = await client.post(BASE_URL, json=payload, headers=headers)
        response.raise_for_status()
        return response.json()["choices"][0]["message"]["content"]
=======
import aiohttp
import os
from bot.config import Config

PROMPTS_DIR = "data/prompts"

async def call_llm(prompt: str, model: str = Config.OPENROUTER_MODEL) -> str:
    headers = {
        "Authorization": f"Bearer {Config.OPENROUTER_API_KEY}",
        "HTTP-Referer": "https://github.com/yourname/news_hive",
        "X-Title": "NewsHive Bot",
        "Content-Type": "application/json"
    }
    payload = {
        "model": model,
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.3
    }
    async with aiohttp.ClientSession() as session:
        async with session.post(Config.OPENROUTER_URL, headers=headers, json=payload) as resp:
            if resp.status != 200:
                raise Exception(f"LLM error: {await resp.text()}")
            data = await resp.json()
            return data["choices"][0]["message"]["content"].strip()

def load_prompt(agent_name: str) -> str:
    path = os.path.join(PROMPTS_DIR, f"{agent_name}_prompt.txt")
    with open(path, "r", encoding="utf-8") as f:
        return f.read()
>>>>>>> 88e30a5 (Теги не работют!!!)
