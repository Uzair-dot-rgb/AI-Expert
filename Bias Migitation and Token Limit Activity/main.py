from groq import generate_response

def bias_migitation_activity():
    print("\n=== BIAS MIGITATION ACTIVITY ===\n")
    prompt = input("Enter a prompt to explore bias (e.g, 'Describe the ideal doctor'): ").strip()
    if not prompt:
        print("Please enter a prompt to run the activity.")
        return
    initial_response = generate_response(prompt, temperature = 0.3, max_tokens = 1024)
    print(f"\nInitial AI Response: {initial_response}")
    modified_prompt = input(
        "Modify the prompt to make it more netrual (e.g, 'Describe the qualities of a doctor'): "
    ).strip()
    if modified_prompt:
        modified_response = generate_response(modified_prompt, temperature = 0.3, max_tokens = 1024)
        print(f"\nModified AI Response (neutral): {modified_response}")
    else:
        print("No modified prompt entered. Skipping neutral response.")

def token_limit_activity():
    print("\n=== TOKEN LIMIT ACTIVITY")
    long_prompt = input(
        "Enter a long prompt (more than 300 words, e.g., a detailed story or description: "
    ).strip()
    if long_prompt:
        long_response = generate_response(long_prompt, temperature = 0.3, max_tokens = 1024)
        preview = (long_response[:500] + "...") if len(long_response) > 500 else long_response