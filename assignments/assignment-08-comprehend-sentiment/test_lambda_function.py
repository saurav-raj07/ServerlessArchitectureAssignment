import unittest
from unittest.mock import patch

from . import lambda_function


class SentimentTests(unittest.TestCase):
    @patch.object(lambda_function.boto3, "client")
    def test_returns_sentiment(self, client_factory):
        client_factory.return_value.detect_sentiment.return_value = {
            "Sentiment": "POSITIVE",
            "SentimentScore": {"Positive": 0.99},
        }
        result = lambda_function.lambda_handler({"review": "Great"}, None)
        self.assertEqual(result["sentiment"], "POSITIVE")


if __name__ == "__main__":
    unittest.main()
