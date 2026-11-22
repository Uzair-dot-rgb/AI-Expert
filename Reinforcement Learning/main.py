from groq import generate_response

def reinforcement_learning_activity():
    print("\n=== REINFORCEMENT LEARNING ACTIVITY ===\n")
    prompt = input("Enter a prompt for the AI model (e.g, 'Describe the lion): ").strip()
    if not prompt:
        print("Please enter a prompt to run activity.")
        return
    initial_response = generate_response(prompt, temperature = 0.3, max_tokens = 1024)
    print(f"\nInitial AI response: {initial_response}")
    try:
        rating = int(input("Ratea the response from 1 (bad) to 5 (good): ")).strip()
        if rating < 1 or rating > 5:
            print("Invalid rating. Using 3.")
            rating = 3
    except ValueError:
        print("Invalid rating. Using 3.")
        rating = 3
    feedback = input("Provide a feedback for improvement: ").strip()
    improved_response = f"{initial_response} (Improved with your feedback {feedback})"
    print(f"\nImproved AI repsonse: {improved_response}")
    print("\nReflection:")
    print("1. How did the model's response improved with your feedback?")
    print("2. How does reinforcement learning help AI to improve its performance over time?")

def role_based_prompt_activity():
    print("\n=== ROLE-BASED PROMPT ACTIVITY ===\n")
    category = input("Enter a category (e.g, science, history, math): ").strip()
    item = input(f"Enter a specific {category} topic (e.g., 'photosynthesis' for science): ").strip()
    if not category or not item:
        print("Please fill in both fields to run the activity.")
        return