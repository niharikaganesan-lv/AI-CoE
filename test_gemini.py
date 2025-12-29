import os
import google.generativeai as genai

# Fetch the key from the system variable we set in Phase 2
api_key = os.environ.get("GEMINI_API_KEY")
genai.configure(api_key=api_key)

# Use the 2.0 version to ensure compatibility
model = genai.GenerativeModel('gemini-2.5-pro')

try:
    response = model.generate_content("Explain the moon landing in one sentence.")
    print("--- Success! ---")
    print(response.text)
except Exception as e:
    print(f"--- Error --- \n{e}")