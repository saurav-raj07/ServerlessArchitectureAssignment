import os
import unittest
from unittest.mock import patch

from . import lambda_function


class EC2StateAlertTests(unittest.TestCase):
    @patch.dict(os.environ, {"SNS_TOPIC_ARN": "arn:aws:sns:region:account:topic"})
    @patch.object(lambda_function.boto3, "client")
    def test_publishes_state_change(self, client_factory):
        client_factory.return_value.publish.return_value = {"MessageId": "message-1"}
        result = lambda_function.lambda_handler({"detail": {"instance-id": "i-test", "state": "running"}}, None)
        client_factory.return_value.publish.assert_called_once()
        self.assertEqual(result["message_id"], "message-1")


if __name__ == "__main__":
    unittest.main()
