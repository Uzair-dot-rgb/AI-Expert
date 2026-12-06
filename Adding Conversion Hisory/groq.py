import config
from openai import OpenAI

GROQ_URL = "https://api.openai.com/v1/groq"
MODELS = getattr(config, "GROQ_MODELS", ["gpt-3.5-turbo", "gpt-4", "qwen/qwen-7b-chat", "qwen/qwen-14b-chat", "qwen/qwen-7b", "qwen/qwen-14b"])

def generate_response(prompt: str, temperature: float = 0.3, max_tokens: int = 512) -> str:
    key = getattr(config, "GROQ_API_KEY", None)
    if not key:
        return "GROQ API key is not set in the configuration."
    c = OpenAI(api_key=key, base_url=GROQ_URL)
    last_error = None
    for model in MODELS:
        try:
            response = c.responses.create(
                model=model,
                input=prompt,
                temperature=temperature,
                max_output_tokens=max_tokens
            )
            return response.choices[0].message.content
        except Exception as e:
            last_err = e    
    return(
        "Groq model failed.\n"
        f"Tried models: {MODELS}\n"
        "Fix:\n"
        "1. Check your GROQ_API_KEY in the configuration.\n"
        "2. Ensure the models are available and correct.\n"
        f"Details: {type(last_err).__name__}: {last_err}"
    )