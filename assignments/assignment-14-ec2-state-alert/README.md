# Assignment 14: EC2 State Change Alerts Using Lambda, EventBridge, and SNS

## Objective

The purpose of this assignment was to monitor EC2 instance state changes and receive an email notification when an instance was started or stopped.

The final workflow was:

```text
EC2 state change -> EventBridge -> Lambda -> SNS -> Email
```

I completed this assignment in the `ap-southeast-2` AWS Region.

## AWS resources I created

### EC2 instance

I used the following EC2 instance for testing:

- Name: `assignment14ec2`
- Instance ID: `i-0cb8646b75d55745b`
- Instance type: `t3.micro`
- Region: `ap-southeast-2`

The instance was running before I started the EventBridge test.

<img src="evidence/Image1.png" alt="EC2 instance before testing" width="900">

### SNS topic

I created a Standard SNS topic named:

```text
serverless-assignment14-ec2-state-alerts
```

The topic was created in `ap-southeast-2`. I added an email subscription and confirmed the subscription from the email sent by AWS.

<img src="evidence/Image2.png" alt="SNS topic and confirmed subscription" width="900">

<img src="evidence/Image6.png" alt="SNS subscription confirmation email" width="900">

### IAM role

I created this Lambda execution role:

```text
serverless-assignment14-ec2-state-alert-role
```

The role has these permissions:

- `AWSLambdaBasicExecutionRole`, for writing Lambda logs to CloudWatch
- `PublishEc2StateAlerts`, an inline policy that allows Lambda to publish messages to the SNS topic

<img src="evidence/Image4.png" alt="IAM role permissions" width="900">

## Lambda function

I created a Lambda function named:

```text
assignment14-ec2-state-alert
```

The function uses Python 3.14 and the handler is:

```text
lambda_function.lambda_handler
```

The code is stored in [lambda_function.py](lambda_function.py). It reads the EC2 instance ID and state from the EventBridge event, then publishes an SNS message containing the instance ID, state, Region, and event time.

<img src="evidence/Image3.png" alt="Lambda function and deployed code" width="900">

The Lambda function uses this environment variable:

```text
SNS_TOPIC_ARN
```

This variable contains the ARN of the SNS topic created for this assignment.

## EventBridge rule

I created an EventBridge rule named:

```text
assignment14-ec2-state-alert-rule
```

The rule was enabled and connected to the `assignment14-ec2-state-alert` Lambda function.

The event pattern used by the rule was:

```json
{
  "source": [
    "aws.ec2"
  ],
  "detail-type": [
    "EC2 Instance State-change Notification"
  ],
  "detail": {
    "state": [
      "pending",
      "running",
      "stopping",
      "stopped",
      "shutting-down",
      "terminated"
    ]
  }
}
```

<img src="evidence/Image10.png" alt="EventBridge trigger connected to Lambda" width="900">

## Manual Lambda test

Before testing the real EC2 state change, I created a Lambda test event named:

```text
manual_ec2_state_change
```

The test event simulated the EC2 instance changing to the `stopped` state. The manual test completed successfully and returned an SNS message ID.

<img src="evidence/Image8.png" alt="Successful manual Lambda test" width="900">

I also received the SNS email for the manual test. The manual test did not actually stop the EC2 instance because it only simulated an EventBridge event.

<img src="evidence/Image9.png" alt="SNS email received from the manual test" width="900">

## Real EventBridge test

To test the complete setup, I stopped the `assignment14ec2` instance from the EC2 console. The instance changed from `Running` to `Stopping` and then to `Stopped`.

<img src="evidence/Image7.png" alt="EC2 instance stopping" width="900">

EventBridge detected the state change and invoked the Lambda function. The Lambda published an SNS message, and I received an email with the subject showing that the instance was stopped.

<img src="evidence/Image12.png" alt="Email received for the stopped state" width="900">

I then started the same EC2 instance again. After it returned to the `Running` state, I received another SNS email.

<img src="evidence/Image11.png" alt="Email received for the running state" width="900">

The CloudWatch logs show that Lambda published alerts for the EC2 instance during the tests.

<img src="evidence/Image13.png" alt="CloudWatch Lambda execution logs" width="900">

## Result

The assignment worked successfully. The manual Lambda test sent a notification, and the real EventBridge test also sent notifications when the EC2 instance was stopped and started.

This confirmed that:

1. EventBridge detected the EC2 state changes.
2. EventBridge invoked the Lambda function.
3. Lambda read the event details correctly.
4. Lambda published the message to SNS.
5. SNS delivered the notification to my confirmed email subscription.

## Files in this folder

- [lambda_function.py](lambda_function.py) - Lambda implementation
- [iam-policy.json](iam-policy.json) - SNS publish permission used by the Lambda role
- [test_lambda_function.py](test_lambda_function.py) - local unit test for the Lambda logic
- [evidence](evidence/) - screenshots collected while completing the assignment
