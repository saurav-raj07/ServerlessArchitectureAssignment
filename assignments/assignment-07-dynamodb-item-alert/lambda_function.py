"""Send an SNS alert when a DynamoDB item changes."""

import json
import os

import boto3


def _plain_value(value):
    """Convert one DynamoDB AttributeValue into a readable Python value."""
    if not isinstance(value, dict) or len(value) != 1:
        return value

    attribute_type, attribute_value = next(iter(value.items()))
    if attribute_type == "M":
        return {key: _plain_value(item) for key, item in attribute_value.items()}
    if attribute_type == "L":
        return [_plain_value(item) for item in attribute_value]
    if attribute_type == "N":
        return attribute_value
    if attribute_type == "NULL":
        return None
    if attribute_type == "BOOL":
        return attribute_value
    return attribute_value


def _image_to_plain(image):
    return {key: _plain_value(value) for key, value in (image or {}).items()}


def lambda_handler(event, context):
    topic_arn = os.environ.get("SNS_TOPIC_ARN")
    if not topic_arn:
        raise RuntimeError("SNS_TOPIC_ARN environment variable is required")

    sns = boto3.client("sns")
    published = []

    for record in event.get("Records", []):
        dynamodb = record.get("dynamodb", {})
        event_name = record.get("eventName", "UNKNOWN")
        keys = _image_to_plain(dynamodb.get("Keys"))
        old_image = _image_to_plain(dynamodb.get("OldImage"))
        new_image = _image_to_plain(dynamodb.get("NewImage"))

        notification = {
            "event_name": event_name,
            "table_name": record.get("eventSourceARN", "").split(":table/")[-1].split("/stream/")[0],
            "keys": keys,
            "old_image": old_image,
            "new_image": new_image,
        }
        response = sns.publish(
            TopicArn=topic_arn,
            Subject=f"DynamoDB item change: {event_name}",
            Message=json.dumps(notification, indent=2),
        )
        published.append(response.get("MessageId"))
        print(
            f"Published DynamoDB alert for {keys}: {response.get('MessageId')}")

    return {"processed_records": len(published), "message_ids": published}
