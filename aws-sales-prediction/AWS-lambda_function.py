import json
import boto3
import os

# Initialize AWS clients
sagemaker_runtime = boto3.client("sagemaker-runtime")
sns = boto3.client("sns")

# Environment variables
SAGEMAKER_ENDPOINT = os.environ.get("SAGEMAKER_ENDPOINT")
SNS_TOPIC_ARN = os.environ.get("SNS_TOPIC_ARN")

# Region encoding mapping (must match your training preprocessing)
region_mapping = {
    "Asia": 0,
    "Europe": 1,
    "Africa": 2,
    "Australia": 3,
    "America": 4
}

def lambda_handler(event, context):
    try:
        # Parse input from API Gateway
        body = event.get("body")
        if isinstance(body, str):
            body = json.loads(body)

        region = body["Region"]
        units_sold = body["UnitsSold"]
        unit_price = body["UnitPrice"]
        revenue_calc = body["RevenueCalc"]

        # Encode Region to numeric value
        encoded_region = region_mapping.get(region)
        if encoded_region is None:
            raise ValueError(f"Unknown region: {region}")

        # Create payload for SageMaker model (CSV format)
        payload = f"{encoded_region},{units_sold},{unit_price},{revenue_calc}"

        # Invoke the SageMaker endpoint
        response = sagemaker_runtime.invoke_endpoint(
            EndpointName=SAGEMAKER_ENDPOINT,
            ContentType="text/csv",
            Body=payload
        )

        result = response["Body"].read().decode("utf-8")
        prediction = float(result)

        # Send success alert to SNS
        if SNS_TOPIC_ARN:
            sns.publish(
                TopicArn=SNS_TOPIC_ARN,
                Subject="SageMaker Prediction Success",
                Message=f"Prediction: {prediction}"
            )

        return {
            "statusCode": 200,
            "body": json.dumps({"prediction": prediction})
        }

    except Exception as e:
        error_message = str(e)

        # Send failure alert to SNS
        if SNS_TOPIC_ARN:
            sns.publish(
                TopicArn=SNS_TOPIC_ARN,
                Subject="SageMaker Prediction Failure",
                Message=error_message
            )

        return {
            "statusCode": 500,
            "body": json.dumps({"error": error_message})
        }
