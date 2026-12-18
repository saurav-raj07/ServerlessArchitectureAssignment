# Assignment 1: Automatically Starting and Stopping EC2 Instances

## Objective

In this assignment, I created a Lambda function that checks the `Action` tag on EC2 instances. The function stops instances tagged `Auto-Stop` and starts instances tagged `Auto-Start`.

I completed this assignment in the AWS Region `ap-southeast-2` (Asia Pacific - Sydney).

## AWS resources used

| Resource | Value |
|---|---|
| Lambda function | `assignment1-autoStartStop` |
| Auto-Start instance | `i-0a8ebade64e4b1a44` (`assignment1-auto-start`) |
| Auto-Stop instance | `i-03b510bda33ecef80` (`assignment1-auto-stop`) |
| Instance type | `t3.micro` |
| Lambda test event | `test_ec2_start_stop` |

## How the Lambda function works

The code is in [`lambda_function.py`](./lambda_function.py).

The function:

1. Creates a Boto3 EC2 client.
2. Finds instances with the `Action` tag set to `Auto-Stop` or `Auto-Start`.
3. Stops an `Auto-Stop` instance only when it is currently running.
4. Starts an `Auto-Start` instance only when it is currently stopped.
5. Prints the affected instance IDs in the Lambda logs.

The required EC2 permissions are listed in [`iam-policy.json`](./iam-policy.json). The Lambda role also needs the standard `AWSLambdaBasicExecutionRole` policy for CloudWatch logging.

## Steps I followed

### 1. Created the two EC2 instances

I opened the EC2 console in the Sydney Region and created two `t3.micro` instances:

```text
assignment1-auto-start
assignment1-auto-stop
```

I added these tags:

| Instance | Tag key | Tag value | Initial state |
|---|---|---|---|
| `assignment1-auto-start` | `Action` | `Auto-Start` | Stopped |
| `assignment1-auto-stop` | `Action` | `Auto-Stop` | Running |

The Auto-Start instance was stopped before running the Lambda test. The Auto-Stop instance was running so that Lambda could stop it.

![Both EC2 instances and the Auto-Start tag](./evidence/Image1.png)

![The Auto-Stop instance and its tag](./evidence/Image2.png)

### 2. Created the Lambda function

I created a Lambda function named `assignment1-autoStartStop` with the AWS-managed Python runtime. I used an execution role with basic Lambda logging permissions and added the EC2 permissions from [`iam-policy.json`](./iam-policy.json).

![Lambda function and deployed Python code](./evidence/Image3.png)

### 3. Added the Lambda code

I replaced the default Lambda code with [`lambda_function.py`](./lambda_function.py) and deployed the function.

The function uses an EC2 filter for the `Action` tag and checks the current instance state before calling `start_instances` or `stop_instances`. This prevents it from trying to start an already-running instance or stop an already-stopped instance.

### 4. Created the manual test event

I created a Lambda test event named `test_ec2_start_stop` with an empty JSON object because the function discovers the instances from their tags:

```json
{}
```

### 5. Invoked the Lambda function

I manually invoked the Lambda function from the AWS console. The response showed:

```json
{
  "stopped_instances": [
    "i-03b510bda33ecef80"
  ],
  "started_instances": [
    "i-0a8ebade64e4b1a44"
  ]
}
```

![Successful Lambda test response](./evidence/Image4.png)

The Lambda log output also showed the start and stop actions:

```text
Starting instance: i-0a8ebade64e4b1a44
Stopping instance: i-03b510bda33ecef80
```

![Lambda log output](./evidence/Image5.png)

### 6. Verified the final EC2 states

After the Lambda invocation, the Auto-Start instance was running and the Auto-Stop instance was stopped.

![Final EC2 instance states](./evidence/Image7.png)

The final result matched the assignment requirements:

| Instance | Tag | Result |
|---|---|---|
| `assignment1-auto-start` | `Action=Auto-Start` | Started by Lambda |
| `assignment1-auto-stop` | `Action=Auto-Stop` | Stopped by Lambda |

## Evidence

All evidence images are stored in the [`evidence`](./evidence/) folder.

### EC2 setup and tags

![Auto-Start instance setup](./evidence/Image1.png)

![Auto-Stop instance setup](./evidence/Image2.png)

### Lambda deployment

![Lambda code](./evidence/Image3.png)

### Lambda test

![Lambda test result](./evidence/Image4.png)

![Lambda test event](./evidence/Image5.png)

![CloudWatch records of the start and stop actions](./evidence/Image6.png)

### Verification

![Final EC2 states](./evidence/Image7.png)

## Local test

The local test uses mocked Boto3 calls and does not start or stop real AWS instances. From the repository root, I can run:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
python -m unittest 'assignments.assignment-01-ec2-auto-start-stop.test_lambda_function'
deactivate
```

## Cleanup

These EC2 instances were created for the assignment. I should stop or terminate them after collecting the evidence so that they do not continue to incur charges.
