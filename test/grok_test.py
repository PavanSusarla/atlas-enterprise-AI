
import os
from dotenv import load_dotenv
from openai import OpenAI, APIStatusError, APIConnectionError

load_dotenv()

key = os.getenv("XAI_API_KEY")

print("API key loaded:", bool(key))
print("API key length:", len(key) if key else 0)
print("Model:", os.getenv("XAI_CHAT_MODEL"))

client = OpenAI(
    api_key=key,
    base_url=os.getenv("XAI_BASE_URL"),
    timeout=120
)

try:
    response = client.responses.create(
        model=os.getenv("XAI_CHAT_MODEL"),
        input="Say hello. Keep your answer under 10 words."
    )

    print("\nSUCCESS!")
    print(response.output_text)

except APIStatusError as e:
    print("\nAPI ERROR")
    print("Status:", e.status_code)
    print("Response:", e.response.text)

except APIConnectionError as e:
    print("\nCONNECTION ERROR:", str(e))

except Exception as e:
    print("\nERROR:", repr(e))
