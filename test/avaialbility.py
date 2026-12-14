
import boto3
from dotenv import load_dotenv
from pathlib import Path
from botocore.exceptions import ClientError

# Load the project's root .env file
load_dotenv(Path(__file__).resolve().parents[1] / ".env")

REGION = "us-east-1"

bedrock = boto3.client("bedrock", region_name=REGION)

def audit_models(modality):
    print(f"\n{'=' * 75}")
    print(f"CHECKING {modality} MODELS")
    print("=" * 75)

    response = bedrock.list_foundation_models(
        byOutputModality=modality
    )

    for model in response.get("modelSummaries", []):
        if model.get("modelLifecycle", {}).get("status") != "ACTIVE":
            continue

        model_id = model["modelId"]
        provider = model.get("providerName", "Unknown")
        name = model.get("modelName", model_id)

        try:
            result = bedrock.get_foundation_model_availability(
                modelId=model_id
            )

            agreement = result.get(
                "agreementAvailability", {}
            ).get("status")

            authorization = result.get("authorizationStatus")
            entitlement = result.get("entitlementAvailability")
            region_status = result.get("regionAvailability")

            ready = (
                agreement == "AVAILABLE"
                and authorization == "AUTHORIZED"
                and entitlement == "AVAILABLE"
                and region_status == "AVAILABLE"
            )

            status = "POTENTIAL CANDIDATE" if ready else "NOT READY"

            print(f"\n[{status}]")
            print(f"Provider:      {provider}")
            print(f"Model:         {name}")
            print(f"Model ID:      {model_id}")
            print(f"Agreement:     {agreement}")
            print(f"Authorization: {authorization}")
            print(f"Entitlement:   {entitlement}")
            print(f"Region:        {region_status}")

        except ClientError as e:
            print(f"\n[CHECK FAILED] {model_id}")
            print(e.response["Error"]["Message"])


if __name__ == "__main__":
    audit_models("EMBEDDING")
    audit_models("TEXT")
