import os
import shutil
import requests
import json

# ======================================================
# 1. PASTE YOUR API KEY HERE
API_KEY = 'YOUR_OPENROUTER_API_KEY' 
# ======================================================

BASE_URL = "https://openrouter.ai/api/v1/chat/completions"
# CHANGED: Using a different free model that is often more stable for new accounts
MODEL = "mistralai/mistral-7b-instruct:free"

def find_pdfs(drive="C:\\"):
    print(f"🔍 Searching C: drive... (Please wait 1-2 minutes)")
    pdf_paths = []
    for root, dirs, files in os.walk(drive):
        for file in files:
            if file.lower().endswith(".pdf"):
                pdf_paths.append(os.path.join(root, file))
    return pdf_paths

def ask_gemini(user_input):
    headers = {"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}
    prompt = f"If user wants to find pdfs, say [find_pdfs]. User: {user_input}"
    data = {"model": MODEL, "messages": [{"role": "user", "content": prompt}]}

    response = requests.post(BASE_URL, headers=headers, data=json.dumps(data))
    result = response.json()

    # --- THIS PART TELLS US THE REAL PROBLEM ---
    if 'error' in result:
        print(f"❌ GEMINI ERROR: {result['error']['message']}")
        return "error"
    
    if 'candidates' not in result:
        print(f"❌ RAW RESPONSE FROM AI: {result}")
        return "error"

    return result['candidates'][0]['content']['parts'][0]['text]

def main():
    print("🤖 Robot CLI Active.")
    while True:
        user_command = input("\nHow can I help? > ")
        if user_command.lower() in ['exit', 'quit']: break
            
        ai_response = ask_gemini(user_command)
        
        if "[find_pdfs]" in ai_response:
            results = find_pdfs()
            print(f"✅ Found {len(results)} PDFs.")
        elif ai_response != "error":
            print(f"Assistant: {ai_response}")

if __name__ == "__main__":
    main()