"""Analyze the sentiment of a review with Amazon Comprehend."""

import os

import boto3


def lambda_handler(event, context):
    review = event.get("review") or event.get("detail", {}).get("review")
    if not isinstance(review, str) or not review.strip():
        raise ValueError("Event must contain a non-empty review string")
    language = os.environ.get("LANGUAGE_CODE", "en")
    comprehend = boto3.client("comprehend")
    response = comprehend.detect_sentiment(Text=review, LanguageCode=language)
    result = {
        "review": review,
        "language": language,
        "sentiment": response["Sentiment"],
        "scores": response["SentimentScore"],
    }
    print(f"Sentiment result: {result}")
    return result
