"""A small, explicit Grover search example for a 2-qubit space."""

from __future__ import annotations

from braket.circuits import Circuit

from .config import TARGET_STATE


def prepare_superposition(circuit: Circuit, qubits: list[int]) -> Circuit:
    """Apply H gates to create an equal superposition over the 2-qubit space.

    Each H gate transforms |0> into (|0> + |1>) / sqrt(2). After applying H to both
    qubits, the state becomes an even superposition over all 4 basis states:

    (|00> + |01> + |10> + |11>) / 2

    This is the starting point for Grover's search.
    """
    for qubit in qubits:
        circuit.h(qubit)
    return circuit


def apply_oracle(circuit: Circuit, qubits: list[int], target_state: str = TARGET_STATE) -> Circuit:
    """Mark the target basis state by applying a phase flip.

    The oracle should make the target state pick up a negative sign:

        |x> -> -|x> if x == target
        |x> ->  |x> otherwise

    For a 2-qubit fixed target state like 11, this can be done with a controlled-Z
    pattern combined with X gates to work on the target basis state.

    Conceptually, the oracle is the problem-specific quantum operation that recognizes
    the answer and flips its phase. This is the key to Grover's search.
    """
    if len(qubits) != 2:
        raise ValueError("This educational example uses exactly 2 qubits.")

    if target_state not in {"00", "01", "10", "11"}:
        raise ValueError(f"Unsupported target state: {target_state}")

    # Convert the target bitstring into qubit indices.
    qb0, qb1 = qubits
    target_bits = [int(bit) for bit in target_state]

    # For a phase flip on |11>, we first map the state to an effective |00> condition
    # using X gates on the qubits that should be 0 in the target.
    if target_bits[0] == 0:
        circuit.x(qb0)
    if target_bits[1] == 0:
        circuit.x(qb1)

    # A controlled-Z flips the phase of |11>. In Braket, this acts on the pair and
    # changes the sign of the amplitude for the computational basis state where both
    # qubits are 1.
    circuit.cz(qb0, qb1)

    # Undo the X operations to restore the computational basis mapping.
    if target_bits[0] == 0:
        circuit.x(qb0)
    if target_bits[1] == 0:
        circuit.x(qb1)

    return circuit


def apply_diffusion(circuit: Circuit, qubits: list[int]) -> Circuit:
    """Apply the Grover diffusion operator.

    The diffusion operator reflects amplitudes about their mean amplitude. In effect,
    it turns a phase flip into an increase in the target state's amplitude while
    reducing the non-target amplitudes.

    For a 2-qubit example, the diffusion operator is implemented as:

        H^⊗2 · X^⊗2 · CZ · X^⊗2 · H^⊗2

    This is the standard reflection around the all-zeros state, expressed in the
    computational basis and used in Grover's amplitude amplification step.
    """
    # Apply H to each qubit to move into the basis in which the reflection is easiest to
    # express.
    for qubit in qubits:
        circuit.h(qubit)

    # Flip the computational basis so that the reflection is performed around |00>.
    for qubit in qubits:
        circuit.x(qubit)

    # A controlled-Z on the pair adds a phase flip to |11>, which is the core of the
    # reflection operator in the 2-qubit case.
    circuit.cz(qubits[0], qubits[1])

    # Undo the basis flip and restore the original basis before the next stage.
    for qubit in qubits:
        circuit.x(qubit)

    for qubit in qubits:
        circuit.h(qubit)

    return circuit


def build_grover_circuit(target_state: str = TARGET_STATE, num_qubits: int = 2) -> Circuit:
    """Construct a 2-qubit Grover search circuit for a fixed target state.

    The circuit follows the standard Grover structure:

    1. Prepare a uniform superposition.
    2. Apply the oracle to mark the target.
    3. Apply diffusion to amplify the marked state.
    4. Measure the qubits.
    """
    if num_qubits != 2:
        raise ValueError("This project uses a 2-qubit Grover example for clarity.")

    circuit = Circuit()
    qubits = list(range(num_qubits))

    prepare_superposition(circuit, qubits)
    apply_oracle(circuit, qubits, target_state=target_state)
    apply_diffusion(circuit, qubits)
    circuit.measure(qubits)

    return circuit
