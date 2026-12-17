import unittest
from unittest.mock import patch

from . import lambda_function


class S3EncryptionMonitorTests(unittest.TestCase):
    @patch.object(lambda_function.boto3, "client")
    def test_reports_buckets_without_encryption(self, client_factory):
        s3 = client_factory.return_value
        s3.list_buckets.return_value = {"Buckets": [{"Name": "encrypted"}, {"Name": "plain"}]}
        s3.get_bucket_encryption.side_effect = [
            {"ServerSideEncryptionConfiguration": {}},
            lambda_function.ClientError(
                {"Error": {"Code": "ServerSideEncryptionConfigurationNotFoundError"}},
                "GetBucketEncryption",
            ),
        ]
        result = lambda_function.lambda_handler({}, None)
        self.assertEqual(result["unencrypted_buckets"], ["plain"])


if __name__ == "__main__":
    unittest.main()
