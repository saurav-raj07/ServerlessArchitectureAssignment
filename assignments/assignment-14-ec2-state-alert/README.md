# Assignment 14: EC2 state-change alerts

## Lambda configuration

- Runtime: Python 3.x
- Handler: `lambda_function.lambda_handler`
- Environment variable: `SNS_TOPIC_ARN`
- IAM: use `iam-policy.json`, replacing the topic ARN with the exact topic resource

Create an SNS topic and subscription, then create an EventBridge rule matching:

```json
{
  "source": ["aws.ec2"],
  "detail-type": ["EC2 Instance State-change Notification"],
  "detail": {"state": ["pending", "running", "stopping", "stopped"]}
}
```

## Test event

```json
{
  "source": "aws.ec2",
  "detail-type": "EC2 Instance State-change Notification",
  "region": "us-east-1",
  "time": "2026-01-01T00:00:00Z",
  "detail": {"instance-id": "i-test", "state": "stopped"}
}
```

## Evidence to capture

Capture the EventBridge/Lambda log and the received SNS email.
