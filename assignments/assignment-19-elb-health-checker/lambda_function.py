"""Check ELB target health and notify SNS when a target is unhealthy."""

import json
import os

import boto3


def lambda_handler(event, context):
    target_group_arn = os.environ.get("TARGET_GROUP_ARN")
    topic_arn = os.environ.get("SNS_TOPIC_ARN")
    if not target_group_arn or not topic_arn:
        raise RuntimeError("TARGET_GROUP_ARN and SNS_TOPIC_ARN are required")
    elbv2 = boto3.client("elbv2")
    targets = elbv2.describe_target_health(TargetGroupArn=target_group_arn).get("TargetHealthDescriptions", [])
    unhealthy = [
        {
            "id": item.get("Target", {}).get("Id"),
            "port": item.get("Target", {}).get("Port"),
            "state": item.get("TargetHealth", {}).get("State"),
            "reason": item.get("TargetHealth", {}).get("Reason"),
        }
        for item in targets
        if item.get("TargetHealth", {}).get("State") != "healthy"
    ]
    result = {"target_count": len(targets), "unhealthy_targets": unhealthy}
    if unhealthy:
        sns = boto3.client("sns")
        sns.publish(
            TopicArn=topic_arn,
            Subject="ELB unhealthy target alert",
            Message=json.dumps(result),
        )
        print(f"Published unhealthy-target alert: {unhealthy}")
    else:
        print(f"All {len(targets)} ELB target(s) are healthy")
    return result
