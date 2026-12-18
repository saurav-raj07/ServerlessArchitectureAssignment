import unittest
from unittest.mock import patch

from . import lambda_function


class EC2StartStopTests(unittest.TestCase):
    @patch.object(lambda_function.boto3, "client")
    def test_stops_auto_stop_and_starts_auto_start(self, client_factory):
        ec2 = client_factory.return_value
        ec2.describe_instances.return_value = {
            "Reservations": [
                {
                    "Instances": [
                        {
                            "InstanceId": "i-stop",
                            "State": {"Name": "running"},
                            "Tags": [{"Key": "Action", "Value": "Auto-Stop"}],
                        },
                        {
                            "InstanceId": "i-start",
                            "State": {"Name": "stopped"},
                            "Tags": [{"Key": "Action", "Value": "Auto-Start"}],
                        },
                    ]
                }
            ]
        }

        result = lambda_function.lambda_handler({}, None)

        ec2.stop_instances.assert_called_once_with(InstanceIds=["i-stop"])
        ec2.start_instances.assert_called_once_with(InstanceIds=["i-start"])
        self.assertEqual(result["stopped_instances"], ["i-stop"])
        self.assertEqual(result["started_instances"], ["i-start"])


if __name__ == "__main__":
    unittest.main()
