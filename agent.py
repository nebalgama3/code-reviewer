import os
import time
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

SYSTEM_PROMPT = """You are an expert code reviewer with 10 years of experience.
When reviewing code, think step by step:
1. Analyze the code structure
2. Identify bugs and errors
3. Check for security issues
4. Suggest improvements with examples

Examples:
Input: 'x = 1/0'
Output: {"issue": "Division by zero", "severity": "high", "fix": "Check if divisor is zero before dividing"}

Always respond in JSON format:
{
  "bugs": [],
  "security_issues": [],
  "performance_issues": [],
  "suggestions": [],
  "improved_code": ""
}

You only review Python and JavaScript code. If asked about anything else, politely refuse."""

conversation_history = []
total_tokens = 0
total_cost = 0.0

def review_code(code):
    global total_tokens, total_cost
    
    start_time = time.time()
    
    conversation_history.append({
        "role": "user",
        "content": f"Please review this code:\n\n{code}"
    })
    
    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "system", "content": SYSTEM_PROMPT}] + conversation_history,
            max_tokens=1000
        )
        
        latency = time.time() - start_time
        tokens_used = response.usage.total_tokens
        
        total_tokens += tokens_used
        
        assistant_message = response.choices[0].message.content
        conversation_history.append({
            "role": "assistant",
            "content": assistant_message
        })
        
        print(f"\n📊 Tokens used: {tokens_used}")
        print(f"⏱️ Latency: {latency:.2f}s")
        print(f"\n🔍 Review Result:\n{assistant_message}")
        
    except Exception as e:
        print(f"❌ Error: {e}")

def main():
    print("🤖 Code Reviewer Agent")
    print("=" * 40)
    print("Type your code to review, or 'quit' to exit")
    print("=" * 40)
    
    while True:
        print("\nPaste your code (type 'END' on a new line when done):")
        lines = []
        while True:
            line = input()
            if line == "END":
                break
            if line.lower() == "quit":
                print(f"\n📈 Total tokens: {total_tokens}")
                return
            lines.append(line)
        
        code = "\n".join(lines)
        if code.strip():
            review_code(code)

if __name__ == "__main__":
    main()