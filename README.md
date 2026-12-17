# Serverless Architecture Assignment

This repository contains Python AWS Lambda and Boto3 implementations for the serverless architecture assignment.

## Assignment scope

The brief requires any four of the ten exercises. Each exercise will be kept self-contained under `assignments/` with:

- Lambda source code
- a least-privilege IAM policy draft
- deployment and testing notes
- a location for evidence screenshots

## Planned exercises

1. EC2 instance start/stop automation
2. S3 cleanup for objects older than 30 days
3. Detection of unencrypted S3 buckets
4. EBS snapshot creation and retention cleanup
5. EC2 auto-tagging on launch
6. AWS billing threshold alerts with SNS
7. DynamoDB item-change alerts with SNS
8. Review sentiment analysis with Amazon Comprehend
9. S3 archival to Glacier
10. ELB 5xx spike alerts with SNS

## Repository layout

```text
assignments/   Lambda implementations, tests, and per-assignment notes
docs/          consolidated setup, testing, and evidence documentation
screenshots/   screenshots captured during AWS testing
```

## Safety

The code is designed to be configured through environment variables and event payloads. Review IAM policies, AWS Region, resource identifiers, retention periods, and cost implications before deployment.
