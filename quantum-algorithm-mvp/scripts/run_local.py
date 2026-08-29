#!/usr/bin/env python3
"""Run the Grover search example locally using Braket's LocalSimulator."""

from __future__ import annotations

from quantum_mvp.config import DEFAULT_SHOTS, TARGET_STATE
from quantum_mvp.runner import run_local_experiment


def main() -> None:
    """Execute the local simulator workflow and print a readable summary."""
    result = run_local_experiment(shots=DEFAULT_SHOTS, target_state=TARGET_STATE, num_qubits=2)

    print("Grover circuit:")
    print(result["circuit"])
    print(f"Shots: {result['shots']}")
    print("Measurement counts:")
    for state, count in result["counts"].items():
        print(f"  {state}: {count}")
    print("Probability distribution:")
    for state, probability in result["probabilities"].items():
        print(f"  {state}: {probability:.4f}")
    print(f"Most likely state: {result['most_likely_state']}")
    print(f"Target state: {result['target_state']}")
    print(f"Probability of target: {result['probability_of_target']:.4f}")
    print(f"Experiment succeeded: {result['success']}")


if __name__ == "__main__":
    import sys

    sys.path.insert(0, "/Users/leon/Documents/GitHub/Quantum-Playground/quantum-algorithm-mvp/src")
    main()
