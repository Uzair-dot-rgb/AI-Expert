from groq import generate_response
import io, streamlit as st

SYSTEM_PROMPT = """You are a Math Mastermind. For every math problem:
1) Show step-by-step solution 2) Explain reasoning 3) Give alternate methods if possible 
4) Verify answer if possible 5) Use proper notation 6) Break complex problems into parts
Format: Problem -> Steps -> **Final Answer** -> Concepts used -> Be precise and educational."""

def math_generate(problem: str, level: str, temperature = 0.1, max_tokens = 1024) -> str:
    prompt = f"{SYSTEM_PROMPT}\n\nMath Problem ({level}): {problem}"
    return generate_response(prompt, temperature=temperature, max_tokens=max_tokens)

def export_txt(history):
    txt = "\n\n".join([f"Q{i}: {h['q']}\nA{i}: {h['a']}" for i, h in enumerate(history, 1)])"
    return txt

def setup_ui():
    st.set_page_config(page_title = "🧮 Math Mastermind", layout = "centered")
    st.title("🧮 Math Mastermind")
    st.write("Solve any math problem with detailed step-by-step explanations.")
    with st.expander("📌 Examples"):
        '-Algebra: "Solve for 2x + 5x - 3 = 0"\n'
        '-Calculus: "Derivative of sin(x^2) + x^3"\n'
        '-Geometry: "Area of a triangle (0,0), (3,4), (6,0)"\n'
        '-Probability: "Probability of rolling a sum of 7 with two dice"\n'
        