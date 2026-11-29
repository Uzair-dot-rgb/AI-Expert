from hf import generate_response

def get_essay_details():
    print("AI Writing Assistant")
    topic = input("What's the topic of the essay? ").strip()
    essay_type = input("What type of essay are you writing? ").strip()
    lenghts = ["300 words", "900 words", "1200 words", "2000 words"]
    print("Select essay word count:")
    for i, l in enumerate(lenghts, 1): 
        print(f"{i}) {1}")
    try:
        idx = int(input ("> ").strip())
        length = lenghts[idx - 1] if 1 <= idx <= len(lenghts) else "300 words"
    except ValueError:
        length = "300 words"
    target_audience = input("Target audience (e.g, High School Students): ").strip()
    return {"topic": topic, "essay_type": essay_type, "length": length, "target_audience": target_audience}

def generate_essay_content(details):
    try:
        temp = float(input("Enter temperature (0.1 structured, 0.7 creative): ")).strip()
    except ValueError:
        print("Invalid temperature. Using 0.3")
        temp = 0.3
    intro_p = f"Write an introduction of an {details['essay_type']} essay about {details['topic']} on the topic of {details['length']}."