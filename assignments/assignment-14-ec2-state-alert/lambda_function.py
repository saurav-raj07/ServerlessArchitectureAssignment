"""Publish an SNS notification for an EC2 state-change EventBridge event."""

import json
import os

import boto3


def lambda_handler(event, context):
    detail = event.get("detail", {})
    instance_id = detail.get("instance-id") or detail.get("instanceId", "unknown")
    state = detail.get("state", "unknown")
    topic_arn = os.environ.get("SNS_TOPIC_ARN")
    if not topic_arn:
        raise RuntimeError("SNS_TOPIC_ARN environment variable is required")
    message = {
        "instance_id": instance_id,
        "state": state,
        "region": event.get("region"),
        "time": event.get("time"),
    }
    sns = boto3.client("sns")
    response = sns.publish(
        TopicArn=topic_arn,
        Subject=f"EC2 state change: {instance_id} is {state}",
        Message=json.dumps(message),
    )
    print(f"Published EC2 state alert for {instance_id}: {response.get('MessageId')}")
    return {"message_id": response.get("MessageId"), "notification": message}
