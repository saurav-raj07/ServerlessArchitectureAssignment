import os
import unittest
from unittest.mock import patch

from . import lambda_function


class DynamoDBItemAlertTests(unittest.TestCase):
    @patch.dict(os.environ, {"SNS_TOPIC_ARN": "arn:aws:sns:region:account:topic"})
    @patch.object(lambda_function.boto3, "client")
    def test_publishes_dynamodb_change(self, client_factory):
        client_factory.return_value.publish.return_value = {"MessageId": "message-1"}
        event = {
            "Records": [
                {
                    "eventName": "MODIFY",
                    "eventSourceARN": "arn:aws:dynamodb:region:account:table/example/stream/time",
                    "dynamodb": {
                        "Keys": {"item_id": {"S": "item-001"}},
                        "OldImage": {"quantity": {"N": "5"}},
                        "NewImage": {"quantity": {"N": "4"}},
                    },
                }
            ]
        }

        result = lambda_function.lambda_handler(event, None)

        client_factory.return_value.publish.assert_called_once()
        self.assertEqual(result["processed_records"], 1)
        self.assertEqual(result["message_ids"], ["message-1"])
        message = client_factory.return_value.publish.call_args.kwargs["Message"]
        self.assertIn('"table_name": "example"', message)


if __name__ == "__main__":
    unittest.main()
