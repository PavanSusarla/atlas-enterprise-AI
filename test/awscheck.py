
import os
import boto3
from pathlib import Path
from dotenv import load_dotenv

# Explicitly load the project's root .env
env_path = Path(__file__).resolve().parents[1] / ".env"

print("ENV file exists:", env_path.exists())
load_dotenv(env_path, override=True)

access_key = os.getenv("AWS_ACCESS_KEY_ID", "").strip()
secret_key = os.getenv("AWS_SECRET_ACCESS_KEY", "").strip()
region = os.getenv("AWS_REGION", "").strip()
session_token = os.getenv("AWS_SESSION_TOKEN", "").strip()

print("\n--- Credential Diagnostics ---")
print("Access key present:", bool(access_key))
print("Access key prefix:", access_key[:4] if access_key else "MISSING")
print("Access key length:", len(access_key))
print("Secret key present:", bool(secret_key))
print("Secret key length:", len(secret_key))
print("Secret has surrounding whitespace:",
      secret_key != secret_key.strip() if secret_key else False)
print("Session token present:", bool(session_token))
print("Region:", region)

if not access_key or not secret_key:
    raise ValueError("AWS credentials missing from .env")

session = boto3.Session(
    aws_access_key_id=access_key,
    aws_secret_access_key=secret_key,
    aws_session_token=session_token or None,
    region_name=region
)

credentials = session.get_credentials()

print("\nCredential method:", credentials.method)
print("Resolved access key:", credentials.access_key[:4] + "****")

# Test AWS authentication independently of Bedrock
sts = session.client("sts")

try:
    identity = sts.get_caller_identity()
    print("\nAWS Authentication Successful!")
    print("Account:", identity["Account"])
    print("ARN:", identity["Arn"])
except Exception as e:
    print("\nAWS Authentication Failed!")
    print(type(e).__name__, str(e))
