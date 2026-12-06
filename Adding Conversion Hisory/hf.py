import config
from huggingface_hub import InferenceClient

MODELS = getattr(
    config,
    "HF_MODELS",
    ["meta-llama/Llama-2-7b-chat-hf"]
)

def generate_response(prompt: str, temperature: float = 0.3, max_tokens: int = 512) -> str:
    key = getattr(config, "HF_API_KEY", None)
    if not key:
        return "Hugging Face API key is not set in the configuration."
    last_error = None
    for m in MODELS:
        try:
            c = InferenceClient(token=key, model=m)
            r = c.chat_completion(
                messages=[{"role": "user", "content": prompt}],
                max_new_tokens=max_tokens,
                temperature=temperature
            )
            return r.choices[0].message.content
        except Exception as e:
            last_error = e
    return(
        "Hugging Face model failed.\n"
        f"Tried models: {MODELS}\n"
        "Fix:\n"
        "1) Check your HF_API_KEY in the configuration.\n"
        "2) Ensure the models are available and correct.\n"
        f"Details: {type(last_error).__name__}: {last_error}"
    )
