# Assignment 19: ELB target health checker

## Lambda configuration

- Runtime: Python 3.x
- Handler: `lambda_function.lambda_handler`
- Environment variables: `TARGET_GROUP_ARN`, `SNS_TOPIC_ARN`
- IAM: use `iam-policy.json`, replacing the topic ARN with the exact topic resource

Create an EventBridge schedule such as `rate(10 minutes)` targeting this Lambda. The function checks target health and publishes an SNS message only when one or more targets are not healthy.

## Test event

```json
{}
```

The target group ARN and SNS topic ARN must be configured before invocation.

## Evidence to capture

Capture a successful health-check log, a test run with an unhealthy target, and the resulting SNS message.
