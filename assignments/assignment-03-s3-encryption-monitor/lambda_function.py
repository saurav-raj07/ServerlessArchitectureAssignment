"""Report S3 buckets that do not have default server-side encryption."""

import boto3
from botocore.exceptions import ClientError


def _has_encryption(s3, bucket_name):
    try:
        s3.get_bucket_encryption(Bucket=bucket_name)
        return True
    except ClientError as exc:
        code = exc.response.get("Error", {}).get("Code")
        if code in {"ServerSideEncryptionConfigurationNotFoundError", "NoSuchServerSideEncryptionConfiguration"}:
            return False
        raise


def lambda_handler(event, context):
    s3 = boto3.client("s3")
    buckets = s3.list_buckets().get("Buckets", [])
    unencrypted = [
        bucket["Name"]
        for bucket in buckets
        if not _has_encryption(s3, bucket["Name"])
    ]
    print(f"Scanned {len(buckets)} bucket(s); unencrypted: {unencrypted}")
    return {"scanned": len(buckets), "unencrypted_buckets": unencrypted}
