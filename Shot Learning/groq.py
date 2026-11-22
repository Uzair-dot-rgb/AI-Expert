import config
from openai import OpenAI

GROQ_URL = "https://api.groq.com/openai/v1"
MODELS = getattr(config, "GROQ_MODELS", ["openai/gpt-oss-20b", "openai/gpt-oss-120b", "qwen/qwen3.8-27b", "allam-2-7b", "allam-2-13b", "allam-2-70b", "mistral/mistral-7b-instruct-v0.1", "mistral/mistral-7b-instruct-v0.2", "mistral/mistral-7b-instruct-v0.3", "mistral/mistral-7b-instruct-v0.4", "mistral/mistral-7b-instruct-v0.5", "mistral/mistral-7b-instruct-v0.6", "mistral/mistral-7b-instruct-v0.7", "mistral/mistral-7b-instruct-v0.8", "mistral/mistral-7b-instruct-v0.9", "mistral/mistral-7b-instruct-v1.0"])

def generate_response(prompt:str, temperature:float = 0.7, max_tokens:int = 512) -> str:
    key = getattr(config, "GROQ_API_KEY", None)
    if not key:
        return "Error: GROQ_API_KEY missing in config.py"
    c = OpenAI(api_key = key, base_url = GROQ_URL)
    last_err = None
    for m in MODELS:
        try:
            r = c.chat.completions.create(
                model = m,
                messages = [{"role":"user", "content":prompt}],
                temperature = temperature,
                max_tokens = max_tokens
            )
            return r.choices[0].message.content
        except Exception as e:
            last_err = e
    return(
        "Groq model failed.\n"
        f"Tried models: {MODELS}\n"
        "Fix:\n"
        "1) Switch to hf by importing hf.py in main.py OR\n"
        "2) Replace Groq model in groq.py (GROQ_MODELS).\n"
        f"Details: {type(last_err).__name__}:{last_err}"
    )