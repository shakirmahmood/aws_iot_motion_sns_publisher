# PIR Motion to SNS Lambda

This Lambda receives a motion_status value and publishes an alert to an Amazon SNS topic when motion is detected.

---

## Prerequisites

- An SNS topic with an email or other subscription already confirmed

---

## Create the Lambda
Create the lambda function on the AWS Console as shown in the lecture.

### Paste the code into the Lambda editor
Replace the `SNS_TOPIC_ARN` and `region_name` with your values if different.
To find the SNS Topic ARN:
1. Search the SNS in the search bar and select the **Simple Notification Service**
1. Click on the **Topics** in the left navigation bar
1. From the table copy the ARN of the topic

### Test the function
Use this event to simulate motion.
```bash
{"motion_status": true}
```
Use this event to simulate no motion.
```bash
{"motion_status": false}
```
### If your Lambda is subscribed to an SNS topic
SNS wraps the message as a string. Use this sample:

```bash
{
  "Records": [
    {
      "Sns": {
        "Message": "{\"motion_status\": true}"
      }
    }
  ]
}
```

## Expected behavior
- When motion_status is true, the function publishes an alert to your SNS topic.
- When motion_status is false, it returns a success response without publishing.

## CloudWatch Logs
Open CloudWatch Logs, then the log group for your function, to see the printed event and status messages. This helps when debugging payload shapes.
