import os
import unittest
from unittest.mock import patch

from . import lambda_function


class ELBHealthCheckerTests(unittest.TestCase):
    @patch.dict(os.environ, {"TARGET_GROUP_ARN": "arn:aws:elasticloadbalancing:region:account:targetgroup/test", "SNS_TOPIC_ARN": "arn:aws:sns:region:account:topic"})
    @patch.object(lambda_function.boto3, "client")
    def test_notifies_for_unhealthy_target(self, client_factory):
        elbv2 = client_factory.return_value
        elbv2.describe_target_health.return_value = {
            "TargetHealthDescriptions": [
                {"Target": {"Id": "i-test", "Port": 80}, "TargetHealth": {"State": "unhealthy", "Reason": "Target.Timeout"}}
            ]
        }
        result = lambda_function.lambda_handler({}, None)
        self.assertEqual(len(result["unhealthy_targets"]), 1)
        client_factory.return_value.publish.assert_called_once()


if __name__ == "__main__":
    unittest.main()
