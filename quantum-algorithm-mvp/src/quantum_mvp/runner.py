"""Local execution helpers for the Grover MVP."""

from __future__ import annotations

from typing import Any

from braket.devices import LocalSimulator

from .config import DEFAULT_SHOTS, TARGET_STATE
from .grover import build_grover_circuit


def _normalize_counts(counts: dict[str, int], shots: int) -> dict[str, float]:
    """Convert raw counts into probabilities."""
    return {state: count / shots for state, count in counts.items()}


def run_local_experiment(
    shots: int = DEFAULT_SHOTS,
    target_state: str = TARGET_STATE,
    num_qubits: int = 2,
) -> dict[str, Any]:
    """Execute the Grover circuit on the local simulator and summarize the result."""
    circuit = build_grover_circuit(target_state=target_state, num_qubits=num_qubits)
    device = LocalSimulator()
    result = device.run(circuit, shots=shots).result()
    counts = result.measurement_counts

    probabilities = _normalize_counts(counts, shots)
    most_likely_state = max(counts.items(), key=lambda item: item[1])[0]
    probability_of_target = probabilities.get(target_state, 0.0)

    success = most_likely_state == target_state and probability_of_target > 0.5

    return {
        "circuit": circuit,
        "shots": shots,
        "counts": dict(sorted(counts.items())),
        "probabilities": dict(sorted(probabilities.items())),
        "most_likely_state": most_likely_state,
        "target_state": target_state,
        "probability_of_target": probability_of_target,
        "success": success,
    }
