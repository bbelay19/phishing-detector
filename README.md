# Phishing Email Detector

An AI-powered cybersecurity tool that analyzes email content and detects phishing attempts using the OpenAI GPT API.

## What it does
- Analyzes email text for phishing indicators
- Identifies red flags such as urgency tactics, suspicious links, and generic greetings
- Returns a risk level: LOW, MEDIUM, or HIGH
- Provides detailed reasoning for the classification

## Technologies Used
- Python
- OpenAI GPT-3.5-turbo API
- Prompt Engineering

## How to Run

1. Clone the repository
2. Install dependencies: `pip3 install openai`
3. Set your OpenAI API key as an environment variable:
   `export OPENAI_API_KEY="your-api-key-here"`
4. Run the program: `python3 phishing_detector.py`
5. Paste email content when prompted and press Enter twice

## Example Output
- Phishing email → Risk Level: HIGH with detailed red flag analysis
- Legitimate email → Risk Level: LOW with reasoning

## Author
Bethlehem Belay — BS in Information Technology, Concentration: Cybersecurity | George Mason University 2026