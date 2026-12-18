"""Start and stop EC2 instances according to their Action tag."""

import boto3


def lambda_handler(event, context):
    ec2 = boto3.client("ec2")
    response = ec2.describe_instances(
        Filters=[
            {"Name": "tag:Action", "Values": ["Auto-Stop", "Auto-Start"]},
            {
                "Name": "instance-state-name",
                "Values": ["pending", "running", "stopping", "stopped"],
            },
        ]
    )

    stopped_instances = []
    started_instances = []

    for reservation in response.get("Reservations", []):
        for instance in reservation.get("Instances", []):
            instance_id = instance["InstanceId"]
            state = instance["State"]["Name"]
            tags = {tag["Key"]: tag["Value"] for tag in instance.get("Tags", [])}

            if tags.get("Action") == "Auto-Stop" and state == "running":
                ec2.stop_instances(InstanceIds=[instance_id])
                stopped_instances.append(instance_id)
                print(f"Stopping instance: {instance_id}")
            elif tags.get("Action") == "Auto-Start" and state == "stopped":
                ec2.start_instances(InstanceIds=[instance_id])
                started_instances.append(instance_id)
                print(f"Starting instance: {instance_id}")

    result = {
        "stopped_instances": stopped_instances,
        "started_instances": started_instances,
    }
    print(f"Result: {result}")
    return result
