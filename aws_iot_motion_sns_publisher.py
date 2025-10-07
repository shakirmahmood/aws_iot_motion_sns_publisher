import json
import boto3

sns_client = boto3.client("sns", region_name="us-east-2")  # match your topic
SNS_TOPIC_ARN = "arn:aws:sns:us-east-2:115205052346:Demo2_591_sns_email"

def lambda_handler(event, context):
    print("Received event:", json.dumps(event, indent=2))

    # Extract payload safely
    try:
        message = json.loads(event["Records"][0]["Sns"]["Message"])
    except Exception:
        message = event if isinstance(event, dict) else {}

    motion_status = message.get("motion_status")
    if motion_status is None:
        return {"statusCode": 400, "body": "Error: motion_status missing"}

    print(f"motion_status: {motion_status}")

    if motion_status is True or str(motion_status).lower() == "true":
        alert_message = "ALERT: Motion detected by PIR sensor."
        sns_client.publish(
            TopicArn=SNS_TOPIC_ARN,
            Message=alert_message,
            Subject="Motion Detected"
        )
        return {"statusCode": 200, "body": "SNS alert sent"}

    return {"statusCode": 200, "body": "No motion detected"}
