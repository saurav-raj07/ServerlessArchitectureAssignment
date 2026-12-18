# Assignment 5: Auto-Tagging EC2 Instances with AWS Lambda

## Objective

Automatically apply tracking tags to an EC2 instance when an EC2 state-change event is received. The Lambda function adds:

```text
ManagedBy    = ServerlessAssignment
AssignmentBy = HeroVired
LaunchDate   = YYYY-MM-DD
```

The work was completed in the AWS Region `ap-southeast-2` (Asia Pacific - Sydney).

## AWS resources used

| Resource | Value observed during testing |
|---|---|
| Lambda function | `assignment5-autotagEc2` |
| EventBridge rule | `autotagEC2` |
| Event bus | `default` |
| Existing EC2 instance | `i-02fa70917eff45f0e` (`travelMemoryapp1`) |
| Additional test EC2 instance | `i-005db8c3485ffeb44` (`testInstance02`) |
| EC2 instance type shown | `t3.micro` |
| Test event name | `mytest` |

## Implementation

The Lambda handler is in [`lambda_function.py`](./lambda_function.py). It:

1. Reads the EC2 instance ID from `event.detail.instance-id`.
2. Creates an EC2 client with Boto3.
3. Builds the `ManagedBy`, custom assignment, and UTC `LaunchDate` tags.
4. Calls `ec2.create_tags` for the instance.
5. Prints the affected instance and tags to CloudWatch Logs.

The handler supports the AWS event field `detail.instance-id` and the alternate `detail.instanceId` spelling used by some test payloads.

The AWS screenshots show the custom key as `AssignmentBy`. The current local handler should use that exact spelling before any future redeployment; check the key spelling if the deployed code and repository code differ.

## Steps performed

### 1. Selected the EC2 test resource

An existing EC2 instance named `travelMemoryapp1` was inspected in the Sydney Region. Its instance ID was `i-02fa70917eff45f0e` and its instance type was `t3.micro`.

The instance ID was used in the Lambda test event. A second instance named `testInstance02` was also used to verify the tagging behavior.

### 2. Created the Lambda function

In the Lambda console:

1. Chose **Author from scratch**.
2. Entered the function name `assignment5-autotagEc2`.
3. Selected the AWS-managed Python runtime.
4. Used the Lambda execution role with basic CloudWatch logging permissions.
5. Replaced the default sample code with [`lambda_function.py`](./lambda_function.py).
6. Deployed the code.

### 3. Granted EC2 tagging permission

The Lambda execution role was given permission to call `ec2:CreateTags` on EC2 instances. The policy draft used for this assignment is stored in [`iam-policy.json`](./iam-policy.json).

The role also retained the basic Lambda logging permission so that invocation output could be written to CloudWatch Logs.

### 4. Created and enabled the EventBridge rule

An EventBridge rule named `autotagEC2` was created on the default event bus and enabled.

The rule used this event pattern:

```json
{
  "source": ["aws.ec2"],
  "detail-type": ["EC2 Instance State-change Notification"],
  "detail": {
    "state": ["running"]
  }
}
```

The Lambda function `assignment5-autotagEc2` was configured as the target. This allows EventBridge to invoke Lambda when an EC2 instance reaches the `running` state.

### 5. Created the Lambda test event

A saved Lambda test event named `mytest` was created with this payload:

```json
{
  "detail": {
    "instance-id": "i-02fa70917eff45f0e",
    "state": "running"
  }
}
```

The test executed successfully. The Lambda invocation completed in approximately 536 ms and returned the instance ID and applied tags.

### 6. Verified the Lambda output

The Lambda output and CloudWatch logs showed that tags were applied to EC2 instances. The logs included entries such as:

```text
Tagged EC2 instance i-02fa70917eff45f0e
Tagged EC2 instance i-005db8c3485ffeb44
```

The logged tags included `ManagedBy=ServerlessAssignment`, `AssignmentBy=HeroVired`, and a UTC launch date.

### 7. Verified the EC2 tags

The EC2 console confirmed the following tags on the test instances:

```text
AssignmentBy = HeroVired
ManagedBy    = ServerlessAssignment
LaunchDate   = 2026-12-18
```

The original `Name` tag remained unchanged.

## Evidence

All evidence images are stored in the [`evidence`](./evidence/) folder and embedded below so they appear directly in the README preview.

### 1. Initial EC2 instance

`travelMemoryapp1`, including its instance ID and existing tags.

![Initial EC2 instance](./evidence/Image1.png)

### 2. Lambda function and deployed code

Lambda function `assignment5-autotagEc2`, deployed Python code, and EventBridge connection.

![Lambda function and deployed code](./evidence/Image2.png)

### 3. EventBridge rule

Enabled rule `autotagEC2` and its EC2 `running` event pattern.

![EventBridge rule](./evidence/Image3.png)

### 4. Successful Lambda test

Saved test event `mytest`, successful response, and Lambda log output.

![Successful Lambda test](./evidence/Image4.png)

### 5. CloudWatch logs

CloudWatch log events showing multiple EC2 tagging invocations.

![CloudWatch logs](./evidence/Image5.png)

### 6. Tags on the first EC2 instance

Tags confirmed on `travelMemoryapp1`.

![Tags on travelMemoryapp1](./evidence/Image6.png)

### 7. Second test instance before tagging

`testInstance02` before the automated tags were applied.

![Second test instance before tagging](./evidence/Image7.png)

### 8. Second instance CloudWatch log

CloudWatch log showing the second test instance being tagged.

![Second instance CloudWatch log](./evidence/Image8.png)

### 9. Tags on the second EC2 instance

Tags confirmed on `testInstance02`.

![Tags on testInstance02](./evidence/Image9.png)

## IAM policy

The least-privilege policy draft is in [`iam-policy.json`](./iam-policy.json). It grants only the EC2 tagging action required by this Lambda, while the standard Lambda execution policy provides CloudWatch logging.

## Local test

Install the development dependency and run the mocked unit test from the repository root:

```bash
python3 -m pip install -r requirements-dev.txt
python3 -m unittest discover -s assignments -p 'test_lambda_function.py'
```

## Cost and cleanup

EC2 instances can incur charges while running. Stop or terminate temporary test instances after collecting evidence, according to the assignment requirements. The EventBridge rule and Lambda function can also be disabled or deleted after grading if they are no longer needed.
