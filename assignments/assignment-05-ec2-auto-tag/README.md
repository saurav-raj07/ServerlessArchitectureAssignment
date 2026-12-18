# Assignment 5: Auto-Tagging EC2 Instances Using AWS Lambda

## Objective

In this assignment, I created an AWS Lambda function that automatically adds tags to an EC2 instance. I used EventBridge to trigger the Lambda function when an EC2 instance changed to the `running` state.

The tags added by my Lambda function were:

```text
ManagedBy    = ServerlessAssignment
AssignmentBy = HeroVired
LaunchDate   = YYYY-MM-DD
```

I completed this assignment in the AWS Region `ap-southeast-2` (Asia Pacific - Sydney).

## AWS resources used

| Resource | Value |
|---|---|
| Lambda function | `assignment5-autotagEc2` |
| EventBridge rule | `autotagEC2` |
| Event bus | `default` |
| Existing EC2 instance for manual testing | `i-02fa70917eff45f0e` (`travelMemoryapp1`) |
| New EC2 instance for EventBridge testing | `i-005db8c3485ffeb44` (`testInstance02`) |
| Instance type | `t3.micro` |
| Lambda test event | `mytest` |

## Lambda code

The Lambda code is in [`lambda_function.py`](./lambda_function.py).

The function does the following:

1. Reads the EC2 instance ID from `detail.instance-id` in the event.
2. Creates an EC2 Boto3 client.
3. Creates the `ManagedBy`, `AssignmentBy`, and `LaunchDate` tags.
4. Applies the tags using `ec2.create_tags`.
5. Prints the instance ID and tags in the Lambda logs.

The IAM policy used by the function is in [`iam-policy.json`](./iam-policy.json). It gives Lambda permission to use `ec2:CreateTags`. The Lambda execution role also had the basic permission needed to write logs to CloudWatch.

## Steps I followed

### 1. Checked an existing EC2 instance

First, I opened the EC2 console in the Sydney Region and selected an existing instance named `travelMemoryapp1`.

The instance ID was:

```text
i-02fa70917eff45f0e
```

I used this existing instance for the first test. I did not use EventBridge for this test; I invoked the Lambda function manually from the Lambda console.

![Existing EC2 instance used for the manual test](./evidence/Image1.png)

### 2. Created the Lambda function

In the Lambda console, I created a function with these settings:

- Function name: `assignment5-autotagEc2`
- Runtime: Python 3.14
- Creation option: Author from scratch
- Region: `ap-southeast-2`

I replaced the default Lambda code with the code from [`lambda_function.py`](./lambda_function.py) and deployed it.

![Lambda function and deployed code](./evidence/Image2.png)

### 3. Added permissions to the Lambda role

I added an inline policy to the Lambda execution role. The policy allowed the function to add tags to EC2 instances:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "AllowTagEC2Instances",
      "Effect": "Allow",
      "Action": ["ec2:CreateTags"],
      "Resource": "arn:aws:ec2:*:*:instance/*"
    }
  ]
}
```

### 4. Manually tested the Lambda function on the existing instance

I created a Lambda test event named `mytest` with the existing instance ID:

```json
{
  "detail": {
    "instance-id": "i-02fa70917eff45f0e",
    "state": "running"
  }
}
```

I ran the test from the Lambda console. The test completed successfully, and the response showed that the tags were applied.

![Successful manual Lambda test](./evidence/Image4.png)

I then opened the existing EC2 instance and confirmed that the new tags were present:

```text
AssignmentBy = HeroVired
ManagedBy    = ServerlessAssignment
LaunchDate   = 2026-12-18
```

![Tags added to the existing EC2 instance](./evidence/Image6.png)

This completed the manual Lambda test.

### 5. Created a new EC2 instance for EventBridge testing

After the manual test worked, I created a second EC2 instance for testing the automatic EventBridge trigger.

The new instance was named:

```text
testInstance02
```

Its instance ID was:

```text
i-005db8c3485ffeb44
```

Before the EventBridge test, the new instance only had its original `Name` tag.

![New EC2 instance before automatic tagging](./evidence/Image7.png)

### 6. Created the EventBridge rule

I created an EventBridge rule named:

```text
autotagEC2
```

The rule was enabled on the default event bus. I configured it to listen for EC2 state-change notifications when an instance entered the `running` state.

The event pattern was:

```json
{
  "source": ["aws.ec2"],
  "detail-type": ["EC2 Instance State-change Notification"],
  "detail": {
    "state": ["running"]
  }
}
```

I selected `assignment5-autotagEc2` as the Lambda target.

![Enabled EventBridge rule](./evidence/Image3.png)

### 7. Tested the EventBridge automation

I started the new EC2 instance. When it reached the `running` state, EventBridge triggered the Lambda function automatically.

The Lambda logs showed that the new instance was tagged:

```text
Tagged EC2 instance i-005db8c3485ffeb44
```

![CloudWatch log showing the new instance being tagged](./evidence/Image8.png)

I then opened the new instance in the EC2 console and confirmed the tags:

```text
AssignmentBy = HeroVired
ManagedBy    = ServerlessAssignment
LaunchDate   = 2026-12-18
```

![Tags added to the new EC2 instance](./evidence/Image9.png)

### 8. Checked the CloudWatch logs

The CloudWatch logs showed successful Lambda invocations for both the manual test and the EventBridge test.

![CloudWatch logs for the Lambda invocations](./evidence/Image5.png)

## Result

The assignment was completed successfully:

- The existing EC2 instance was tagged through a manual Lambda invocation.
- The new EC2 instance was tagged automatically through EventBridge and Lambda.
- The tags were visible in the EC2 console.
- The Lambda invocations and tag operations were recorded in CloudWatch Logs.

## Local test verification

I also tested the Lambda handler locally. macOS did not allow me to install Python packages globally because the system Python environment is externally managed, so I created a project virtual environment instead.

From the repository root, I ran:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
python -m unittest 'assignments.assignment-05-ec2-auto-tag.test_lambda_function'
```

The Assignment 5 test completed successfully. After testing, the virtual environment can be left with:

```bash
deactivate
```

## Cleanup

The second EC2 instance was created only for testing. I should stop or terminate it after collecting the evidence so that it does not continue to incur charges. The EventBridge rule and Lambda function can also be disabled or deleted after the assignment is submitted.
