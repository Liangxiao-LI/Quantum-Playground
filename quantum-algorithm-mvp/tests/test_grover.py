"""Tests for the educational Grover search circuit and local execution."""

from __future__ import annotations

from quantum_mvp.grover import build_grover_circuit
from quantum_mvp.runner import run_local_experiment


def test_build_grover_circuit_creates_circuit() -> None:
    circuit = build_grover_circuit()
    assert circuit is not None


def test_grover_circuit_has_expected_qubits() -> None:
    circuit = build_grover_circuit()
    assert len(circuit.qubits) == 2


def test_local_execution_completes() -> None:
    result = run_local_experiment(shots=1000, target_state="11", num_qubits=2)
    assert result["success"] is True
    assert result["counts"]


def test_marked_state_is_most_likely() -> None:
    result = run_local_experiment(shots=1000, target_state="11", num_qubits=2)
    assert result["most_likely_state"] == "11"


def test_target_probability_above_threshold() -> None:
    result = run_local_experiment(shots=1000, target_state="11", num_qubits=2)
    assert result["probability_of_target"] > 0.8
