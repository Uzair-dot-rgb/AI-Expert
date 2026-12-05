import config
from huggingface_hub import InferenceClient

MODELS = getattr(
    config,
    "HF_MODELS",
    ["meta-llama/Llama-3.1-8B-Instruct"]
)

def generate_response(prompt: str, temperature: float = 0.3, max_tokens: int = 512) -> str:
    key = getattr(config, "HF_API_KEY", None)
    if not key:
        return "Error: HF_API_KEY missing in config.py"
    c = InferenceClient(token=key)
    last_err = None
    for model in MODELS:
        try:
            response = c.text_generation(
                model=model,
                inputs=prompt,
                parameters={"temperature": temperature, "max_new_tokens": max_tokens}
            )
            return response.generated_text
        except Exception as e:
            last_err = e
    return(
        "HuggingFace model failed.\n"
        f"Tried models: {MODELS}\n"
        "1) Switch to groq by importing groq.py in main.py OR\n"
        "2) Replace HuggingFace model in hf.py\n"
        f"Details: {type(last_err).__name__}: {last_err}"
    )