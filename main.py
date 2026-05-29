

import time
import random
from typing import List, Dict, Optional

# Install required library: pip install duckduckgo_search
try:
    from duckduckgo_search import DDGS
except ImportError:
    print("Error: 'duckduckgo_search' not installed.")
    print("Run: pip install duckduckgo_search")
    exit(1)

# ----------------------------------------------------------------------
# Configuration
# ----------------------------------------------------------------------
MAX_RESULTS = 3          # Number of search results to show
USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"

# ----------------------------------------------------------------------
# Web search (no key)
# ----------------------------------------------------------------------
def web_search(query: str, max_results: int = MAX_RESULTS) -> List[Dict]:
    """Search DuckDuckGo and return list of results with title, body, href."""
    try:
        with DDGS() as ddgs:
            results = list(ddgs.text(query, max_results=max_results))
        return results
    except Exception as e:
        print(f"[Search error] {e}")
        return []

def format_answer(question: str, results: List[Dict]) -> str:
    """Format search results into a natural answer."""
    if not results:
        return f"Sorry, I couldn't find any information about '{question}'. Please try a different wording."

    answer = f"📡 Here's what I found for **{question}**:\n\n"
    for i, res in enumerate(results, 1):
        title = res.get('title', 'No title')
        snippet = res.get('body', 'No description')
        link = res.get('href', '#')
        answer += f"{i}. **{title}**\n   {snippet}\n   🔗 {link}\n\n"
    return answer

# ----------------------------------------------------------------------
# Main chat loop
# ----------------------------------------------------------------------
def chat():
    print("\n🤖 **Online Assistant (No API Key Required)**")
    print("   I search the web for every question you ask.")
    print("   Type 'exit' or 'quit' to stop.\n")

    while True:
        user_input = input("You: ").strip()
        if not user_input:
            continue
        if user_input.lower() in ("exit", "quit", "bye"):
            print("Assistant: Goodbye! Have a great day.")
            break

        print("Assistant: Searching online...")
        time.sleep(random.uniform(0.5, 1.2))  # Simulate thinking

        results = web_search(user_input)
        response = format_answer(user_input, results)
        print(f"Assistant: {response}\n")

if __name__ == "__main__":
    chat()