import unittest
from unittest.mock import patch

from . import lambda_function


class EC2AutoTagTests(unittest.TestCase):
    @patch.object(lambda_function.boto3, "client")
    def test_tags_instance_from_event(self, client_factory):
        result = lambda_function.lambda_handler({"detail": {"instance-id": "i-test"}}, None)
        client_factory.return_value.create_tags.assert_called_once()
        self.assertEqual(result["instance_id"], "i-test")
        self.assertEqual(result["tags"][0], {"Key": "ManagedBy", "Value": "ServerlessAssignment"})


if __name__ == "__main__":
    unittest.main()
