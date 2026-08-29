"""Simple configuration values for the Grover algorithm MVP."""

from __future__ import annotations

import os
from typing import Optional

DEFAULT_SHOTS = 1000
TARGET_STATE = "11"


def get_aws_config() -> dict:
    """Read optional AWS configuration from environment variables."""
    return {
        "aws_region": os.getenv("AWS_REGION", "us-east-1"),
        "device_arn": os.getenv("BRAKET_DEVICE_ARN"),
        "s3_bucket": os.getenv("BRAKET_S3_BUCKET"),
    }


def validate_aws_config() -> Optional[str]:
    """Return an error string if AWS config is missing or invalid."""
    cfg = get_aws_config()
    if not cfg["device_arn"]:
        return "BRAKET_DEVICE_ARN is required. Set it in the environment or AWS config."
    if not cfg["s3_bucket"]:
        return "BRAKET_S3_BUCKET is required for Braket task output configuration."
    return None
