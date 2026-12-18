"""Tag a newly launched EC2 instance with the current UTC date."""

import os
from datetime import datetime, timezone

import boto3


def _instance_id(event):
    detail = event.get("detail", {})
    instance_id = detail.get("instance-id") or detail.get("instanceId")
    if not instance_id:
        raise ValueError("Event must contain detail.instance-id")
    return instance_id


def lambda_handler(event, context):
    instance_id = _instance_id(event)
    ec2 = boto3.client("ec2")
    tags = [
        {"Key": "ManagedBy", "Value": "ServerlessAssignment"},
        {"Key": "AssigmentBy", "Value": "HeroVired"},
        {"Key": os.environ.get("DATE_TAG_KEY", "LaunchDate"), "Value": datetime.now(timezone.utc).date().isoformat()},
    ]
    ec2.create_tags(Resources=[instance_id], Tags=tags)
    print(f"Tagged EC2 instance {instance_id}: {tags}")
    return {"instance_id": instance_id, "tags": tags}
