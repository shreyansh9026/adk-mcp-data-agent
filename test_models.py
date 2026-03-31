import google.generativeai as genai
import os
import io

from dotenv import load_dotenv
load_dotenv()

genai.configure(api_key=os.environ.get("GOOGLE_API_KEY"))

with io.open("models_out_utf8.txt", mode="w", encoding="utf-8") as f:
    f.write("Available models:\n")
    try:
        for m in genai.list_models():
            if 'generateContent' in m.supported_generation_methods:
                f.write(str(m.name) + "\n")
    except Exception as e:
        f.write("Error:" + str(e) + "\n")
