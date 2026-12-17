# Implementation and submission plan

## Selected assignments

This repository implements Assignments 3, 5, 8, 14, and 19. The five were selected because their handlers are small, their behavior is easy to demonstrate in CloudWatch Logs, and they cover S3, EC2, EventBridge, SNS, Comprehend, and ELB.

## Deployment workflow

For each assignment:

1. Create the AWS resources described in that assignment's README.
2. Create a Python 3.x Lambda function and upload `lambda_function.py`.
3. Configure the environment variables listed in the README.
4. Attach only the IAM permissions in `iam-policy.json`.
5. Configure the EventBridge trigger, if applicable.
6. Invoke the function with the sample event and review CloudWatch Logs.
7. Capture screenshots in `screenshots/` and record the results in the assignment README.

Never test destructive actions against production resources. Use a dedicated AWS account or clearly tagged test resources.
