
import os
import boto3
from pathlib import Path
from dotenv import load_dotenv

env_path = Path(__file__).resolve().parents[1] / ".env"
load_dotenv(env_path, override=True)

session = boto3.Session(
    aws_access_key_id=os.getenv("AWS_ACCESS_KEY_ID").strip(),
    aws_secret_access_key=os.getenv("AWS_SECRET_ACCESS_KEY").strip(),
    region_name=os.getenv("AWS_REGION", "us-east-1")
)

client = session.client("bedrock-runtime")

try:
    response = client.converse(
        modelId=os.getenv("BEDROCK_CHAT_MODEL"),
        messages=[
            {
                "role": "user",
                "content": [{"text": "Explain RAG in one sentence."}]
            }
        ],
        inferenceConfig={"maxTokens": 100}
    )

    print("Nova Lite SUCCESS")
    print(response["output"]["message"]["content"][0]["text"])

except Exception as e:
    print("Nova Lite FAILED")
    print(type(e).__name__, str(e))
