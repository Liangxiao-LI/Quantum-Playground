#!/usr/bin/env python3
"""Optional AWS Braket execution entry point.

This file intentionally fails safely when AWS configuration is missing so the local
learning workflow remains cheap, simple, and reproducible.
"""

from __future__ import annotations

import os

from quantum_mvp.config import DEFAULT_SHOTS, TARGET_STATE, get_aws_config, validate_aws_config
from quantum_mvp.grover import build_grover_circuit


def main() -> None:
    """Submit a Grover circuit to a Braket device if configuration is present."""
    cfg = get_aws_config()
    error = validate_aws_config()
    if error:
        raise RuntimeError(
            "AWS Braket execution is not configured. Set AWS_REGION, BRAKET_DEVICE_ARN, and "
            "BRAKET_S3_BUCKET, then rerun this script. "
            "This project is designed to run locally by default and avoid unnecessary cloud cost."
        )

    device_arn = cfg["device_arn"]
    region = cfg["aws_region"]
    s3_bucket = cfg["s3_bucket"]

    if not os.getenv("AWS_PROFILE") and not os.getenv("AWS_ACCESS_KEY_ID"):
        raise RuntimeError(
            "AWS credentials are missing. Configure your AWS CLI profile or export AWS_ACCESS_KEY_ID/AWS_SECRET_ACCESS_KEY."
        )

    from braket.aws import AwsDevice

    circuit = build_grover_circuit(target_state=TARGET_STATE, num_qubits=2)
    device = AwsDevice(device_arn=device_arn)

    print(f"Submitting Grover circuit to Braket device: {device_arn}")
    print(f"AWS region: {region}")
    print(f"S3 bucket: {s3_bucket}")
    print(f"Shots: {DEFAULT_SHOTS}")
    print(circuit)

    task = device.run(circuit, shots=DEFAULT_SHOTS)
    print(f"Task ARN: {task.arn}")

    result = task.result()
    counts = result.measurement_counts
    print("Measurement counts:")
    for state, count in sorted(counts.items()):
        print(f"  {state}: {count}")


if __name__ == "__main__":
    import sys

    sys.path.insert(0, "/Users/leon/Documents/GitHub/Quantum-Playground/quantum-algorithm-mvp/src")
    try:
        main()
    except RuntimeError as exc:
        print(f"AWS execution skipped: {exc}")
        raise SystemExit(0)
