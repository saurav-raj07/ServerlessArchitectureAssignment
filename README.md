# Serverless Architecture Assignment

This repository contains Python AWS Lambda and Boto3 implementations for five selected exercises from the serverless architecture assignment.

## Assignment scope

The brief requires any four exercises. We are completing five. Each exercise is self-contained under `assignments/` with:

- Lambda source code
- a least-privilege IAM policy draft
- deployment and testing notes
- a location for evidence screenshots

## Planned exercises

3. Detection of unencrypted S3 buckets
5. EC2 auto-tagging on launch
8. Review sentiment analysis with Amazon Comprehend
14. EC2 state-change alerts with SNS
19. ELB target health checker with SNS

## Repository layout

```text
assignments/   Lambda implementations, tests, and per-assignment notes
docs/          consolidated setup, testing, and evidence documentation
screenshots/   screenshots captured during AWS testing
```

## Local verification

The handlers are written so their AWS clients can be mocked locally. Install the development dependency and run the test suite with:

```bash
python3 -m pip install -r requirements-dev.txt
python3 -m unittest discover -s assignments -p 'test_*.py'
```

## Safety

The code is designed to be configured through environment variables and event payloads. Review IAM policies, AWS Region, resource identifiers, retention periods, and cost implications before deployment.
