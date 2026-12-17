# Assignment 8: Analyze review sentiment

## Lambda configuration

- Runtime: Python 3.x
- Handler: `lambda_function.lambda_handler`
- IAM: use `iam-policy.json`
- Optional environment variable: `LANGUAGE_CODE` (default: `en`)

Amazon Comprehend must be available in the selected Region. The role only needs `comprehend:DetectSentiment`.

## Test event

```json
{"review": "The setup was simple and the result was excellent."}
```

## Evidence to capture

Capture the invocation response and CloudWatch log showing the sentiment and score values.
