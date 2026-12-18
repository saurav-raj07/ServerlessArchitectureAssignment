# Assignment 7: DynamoDB Item Change Alert Using Lambda, Boto3, and SNS

## Objective

The objective of this assignment was to send an email alert whenever an item in a DynamoDB table was modified.

The final workflow was:

```text
DynamoDB item update -> DynamoDB Stream -> Lambda -> SNS -> Email
```

I completed this assignment in the `ap-southeast-2` AWS Region.

## DynamoDB table setup

I created a DynamoDB table named:

```text
serverless-assignment7-items
```

The table uses this primary key:

```text
item_id (String)
```

I used **On-demand** capacity mode and kept the table class as **Standard**.

![DynamoDB table](evidence/Image1.png)

I added two items to the table. The items were:

```text
item-001 - Wireless Keyboard - quantity 4 - available
item-002 - Wireless Mouse - quantity 10 - available
```

![DynamoDB items](evidence/Image3.png)

## DynamoDB Stream

I enabled DynamoDB Streams for the table and selected:

```text
New and old images
```

This view type stores the complete item before the change and the complete item after the change. I used this so the notification could show the difference between the old and new values.

![DynamoDB Stream enabled](evidence/Image2.png)

## SNS setup

I created a Standard SNS topic named:

```text
serverless-assignment7-dynamodb-alerts
```

I added an email subscription and confirmed it from my email inbox. The subscription status showed **Confirmed**.

![Confirmed SNS subscription](evidence/Image4.png)

## IAM role

I created this Lambda execution role:

```text
serverless-assignment7-dynamodb-alert-role
```

The role contains these permissions:

- `AWSLambdaBasicExecutionRole`, to write logs to CloudWatch
- `AWSLambdaDynamoDBExecutionRole`, to read DynamoDB Stream records
- `PublishDynamoDBAlerts`, to publish messages to the Assignment 7 SNS topic

![IAM role permissions](evidence/Image6.png)

The policy used by the role is stored in [iam-policy.json](iam-policy.json).

## Lambda function

I created a Lambda function named:

```text
assignment7-dynamodb-item-alert
```

The function uses Python 3.14 and the handler is:

```text
lambda_function.lambda_handler
```

The Lambda code is stored in [lambda_function.py](lambda_function.py). It processes the DynamoDB Stream records and reads:

- The event type, such as `MODIFY`
- The item key
- The old item image
- The new item image

It then sends these details to SNS as a JSON message.

![Lambda function and DynamoDB trigger](evidence/Image5.png)

The Lambda function uses the following environment variable:

```text
SNS_TOPIC_ARN
```

The value is the ARN of the `serverless-assignment7-dynamodb-alerts` topic.

## Connecting the DynamoDB Stream to Lambda

I added the DynamoDB table as a Lambda trigger. The trigger was created for:

```text
serverless-assignment7-items
```

I used the `Latest` starting position so Lambda would process new changes made after the trigger was connected.

## Testing

To test the setup, I changed the quantity of `item-001` from `5` to `4`. This generated a `MODIFY` record in the DynamoDB Stream.

The notification contained the old and new item values:

```text
Old quantity: 5
New quantity: 4
```

![SNS DynamoDB modification alert](evidence/Image7.png)

The email also showed the item key, table name, event type, and the old and new images.

CloudWatch showed that Lambda processed the record and published the SNS message successfully.

![CloudWatch Lambda log](evidence/Image8.png)

## Result

The assignment worked successfully. When I modified an item in DynamoDB, the change was written to the DynamoDB Stream. Lambda read the stream record and published an SNS notification. I then received the alert by email.

This confirmed that:

1. DynamoDB stored the items correctly.
2. DynamoDB Streams captured the item modification.
3. Lambda received the stream record.
4. Lambda extracted the old and new item values.
5. Lambda published the change to SNS.
6. SNS delivered the alert to the confirmed email subscription.

## Files in this folder

- [lambda_function.py](lambda_function.py) - Lambda implementation
- [iam-policy.json](iam-policy.json) - SNS publish policy
- [test_lambda_function.py](test_lambda_function.py) - local unit test
- [evidence](evidence/) - screenshots collected during the assignment
