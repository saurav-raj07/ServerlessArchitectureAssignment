# Assignment 3: Monitor unencrypted S3 buckets

## Lambda configuration

- Runtime: Python 3.x
- Handler: `lambda_function.lambda_handler`
- IAM: use `iam-policy.json`

The function lists every bucket visible to the role and reports buckets for which `GetBucketEncryption` returns the standard missing-configuration error. It does not change bucket configuration.

## Test event

```json
{}
```

## Evidence to capture

Capture the Lambda invocation result and CloudWatch log showing the number of scanned buckets and the unencrypted bucket list. Store evidence in `/screenshots/` and note the filename here.
