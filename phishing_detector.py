import os
import openai

client = openai.OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))
def analyze_email(email_text):
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": "You are a cybersecurity expert. Analyze the email below and determine if it is a phishing attempt or legitimate. Explain your reasoning and give a risk level: LOW, MEDIUM, or HIGH."},
            {"role": "user", "content": f"Email content:\n{email_text}"}
        ]
    )
    return response.choices[0].message.content

if __name__ == "__main__":
    print("=== Phishing Email Detector ===")
    print("Paste your email content below. Press Enter twice when done.")
    
    lines = []
    while True:
        line = input()
        if line == "":
            break
        lines.append(line)
    
    email_text = "\n".join(lines)
    
    print("\nAnalyzing...\n")
    result = analyze_email(email_text)
    print("ANALYSIS RESULT:")
    print(result)