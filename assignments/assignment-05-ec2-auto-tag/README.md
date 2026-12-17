# Assignment 5: Auto-tag EC2 instances on launch

## Lambda configuration

- Runtime: Python 3.x
- Handler: `lambda_function.lambda_handler`
- IAM: use `iam-policy.json`
- Optional environment variable: `DATE_TAG_KEY` (default: `LaunchDate`)

Create an EventBridge rule for EC2 instance state changes with `detail.state` equal to `pending` or `running`, and target this Lambda. The function expects the instance ID in `detail.instance-id`.

## Test event

```json
{
  "detail": {"instance-id": "i-0123456789abcdef0", "state": "running"}
}
```

## Evidence to capture

Capture the EventBridge invocation log and the EC2 console showing `ManagedBy=ServerlessAssignment` and the generated launch-date tag.

## Evidence collected

### 1. Lambda creation form

The AWS Lambda creation form was configured for a Python 3.14 function named `serverless_assignment5_auto_tags`. The screenshot records the initial setup before the function is created.

![Assignment 5 Lambda creation form](../../screenshots/assignment-05-01-lambda-create-form.png)
