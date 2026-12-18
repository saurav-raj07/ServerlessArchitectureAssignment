# Serverless Architecture Assignment

This repository contains the four serverless architecture assignments that I completed using AWS Lambda, Boto3, EC2, DynamoDB, EventBridge, and SNS.

The assignment required four exercises. I completed the following four:

| Assignment | Topic | Main AWS services | Result |
|---|---|---|---|
| 1 | Automatically start and stop EC2 instances using tags | Lambda, Boto3, EC2 | Successful |
| 5 | Automatically tag EC2 instances when they start | Lambda, Boto3, EventBridge, EC2 | Successful |
| 7 | Send an alert when a DynamoDB item changes | DynamoDB, DynamoDB Streams, Lambda, Boto3, SNS | Successful |
| 14 | Send an alert when an EC2 instance changes state | EC2, EventBridge, Lambda, Boto3, SNS | Successful |

All AWS testing was completed in the `ap-southeast-2` Region.

## Repository details

- GitHub repository: [ServerlessArchitectureAssignment](https://github.com/saurav-raj07/ServerlessArchitectureAssignment)
- Branch: `main`

## Proof of completion

Each completed assignment has its own README with the steps I followed, the AWS resource names, the code used, and screenshots from the successful tests.

### Assignment 1: EC2 automatic start and stop

I created two EC2 instances and used the `Action` tag to control what Lambda did:

- `Action=Auto-Start` caused Lambda to start the instance.
- `Action=Auto-Stop` caused Lambda to stop the instance.

The Lambda test response showed that one instance was started and the other was stopped. I also verified the final states in the EC2 console.

- [Assignment 1 README](assignments/assignment-01-ec2-auto-start-stop/README.md)
- [Assignment 1 evidence](assignments/assignment-01-ec2-auto-start-stop/evidence/)
- [Assignment 1 Lambda code](assignments/assignment-01-ec2-auto-start-stop/lambda_function.py)

### Assignment 5: EC2 automatic tagging

I created a Lambda function that adds tags to EC2 instances. I tested it in two ways:

1. I manually invoked Lambda for an existing EC2 instance.
2. I started a new EC2 instance and used EventBridge to invoke Lambda automatically when the instance entered the `running` state.

The EC2 console showed the tags after both tests, and CloudWatch showed successful Lambda invocations.

- [Assignment 5 README](assignments/assignment-05-ec2-auto-tag/README.md)
- [Assignment 5 evidence](assignments/assignment-05-ec2-auto-tag/evidence/)
- [Assignment 5 Lambda code](assignments/assignment-05-ec2-auto-tag/lambda_function.py)

### Assignment 7: DynamoDB item change alert

I created a DynamoDB table named `serverless-assignment7-items` with `item_id` as the String partition key. I enabled DynamoDB Streams with the **New and old images** view type.

I then connected the stream to the `assignment7-dynamodb-item-alert` Lambda function. When I changed the quantity of `item-001` from `5` to `4`, the following happened:

```text
DynamoDB item update -> DynamoDB Stream -> Lambda -> SNS -> Email
```

The SNS email showed the `MODIFY` event, the item key, the old image, and the new image. CloudWatch also showed that Lambda published the alert successfully.

- [Assignment 7 README](assignments/assignment-07-dynamodb-item-alert/README.md)
- [Assignment 7 evidence](assignments/assignment-07-dynamodb-item-alert/evidence/)
- [Assignment 7 Lambda code](assignments/assignment-07-dynamodb-item-alert/lambda_function.py)

### Assignment 14: EC2 state-change alert

I created an EventBridge rule that listens for EC2 state changes and invokes the `assignment14-ec2-state-alert` Lambda function. Lambda publishes the event details to the `serverless-assignment14-ec2-state-alerts` SNS topic.

I tested the setup by stopping and starting the `assignment14ec2` instance. I received email alerts for both the `stopped` and `running` states. CloudWatch logs also showed the published alerts.

- [Assignment 14 README](assignments/assignment-14-ec2-state-alert/README.md)
- [Assignment 14 evidence](assignments/assignment-14-ec2-state-alert/evidence/)
- [Assignment 14 Lambda code](assignments/assignment-14-ec2-state-alert/lambda_function.py)

## Repository layout

```text
assignments/
  assignment-01-ec2-auto-start-stop/
  assignment-05-ec2-auto-tag/
  assignment-07-dynamodb-item-alert/
  assignment-14-ec2-state-alert/
```

Each assignment folder contains:

- `lambda_function.py` - Lambda implementation
- `iam-policy.json` - IAM permissions used by the function
- `test_lambda_function.py` - local unit test using mocked AWS calls
- `README.md` - setup steps, testing notes, and results
- `evidence/` - screenshots from the AWS console and successful tests

## Local verification

The local tests mock the AWS clients, so they do not start or stop instances, modify DynamoDB, or send real SNS messages.

From the repository root, I can run the tests with:

```bash
source .venv/bin/activate
python -m unittest 'assignments.assignment-01-ec2-auto-start-stop.test_lambda_function'
python -m unittest 'assignments.assignment-05-ec2-auto-tag.test_lambda_function'
python -m unittest 'assignments.assignment-07-dynamodb-item-alert.test_lambda_function'
python -m unittest 'assignments.assignment-14-ec2-state-alert.test_lambda_function'
deactivate
```

## Cleanup and cost awareness

The AWS resources were created for learning and testing. After submitting the assignment, I should review and remove resources that are no longer needed, including unused EC2 instances, DynamoDB tables, Lambda functions, EventBridge rules, DynamoDB Streams, and SNS topics/subscriptions.
