# Quantum Algorithm MVP

This repository is a minimal, educational project for understanding how a simple quantum algorithm is structured, simulated locally, and prepared for execution on Amazon Braket.

## What this project does

This project builds a small Grover search example for a 2-qubit search space. The algorithm searches over the four basis states:

- 00
- 01
- 10
- 11

The marked state is:

- 11

The program creates a circuit, runs it in a local simulator, and reports the measurement results. The goal is to make the structure of a quantum algorithm clear, not to create a large production framework.

## What is Grover's algorithm?

Classical search checks possibilities one by one. For a search space of size $N$, the classical cost is typically $O(N)$ in the worst case.

Grover's algorithm uses quantum amplitude amplification to reduce the search cost to roughly $O(\sqrt{N})$. In a very small example like 2 qubits, the advantage is not practical, but the idea is still very useful for learning how quantum search works.

This project is intentionally tiny and educational. It shows the mechanics of:

- preparation of a uniform superposition,
- oracle marking of a target state,
- diffusion operator amplification of the target amplitude,
- and final measurement.

## The problem we solve

We are searching among the four states:

```
00
01
10
11
```

The target is:

```
11
```

The state evolution is:

```
|00>
  ↓
Hadamard gates
  ↓
equal superposition
  ↓
oracle
  ↓
target gets negative phase
  ↓
diffusion
  ↓
target amplitude amplified
  ↓
measurement
```

## Core quantum concepts

A qubit is a two-level quantum system. Its state can be written as:

```
|ψ> = α|0> + β|1>
```

where $|α|^2 + |β|^2 = 1$.

- qubit: a quantum bit
- basis state: a computational basis vector such as $|0\rangle$ or $|1\rangle$
- superposition: a weighted combination of basis states
- amplitude: the complex coefficient in front of a basis state
- probability: the squared magnitude of an amplitude
- phase: a sign or complex phase that changes interference
- measurement: collapsing the state to a classical bitstring
- quantum gate: a unitary operation that changes the state
- oracle: a problem-specific gate that marks the target state
- amplitude amplification: the Grover step that boosts the target amplitude

## Project architecture

The repository is intentionally small:

- `src/quantum_mvp/grover.py`: explicit Grover circuit construction
- `src/quantum_mvp/runner.py`: local simulation and result analysis
- `src/quantum_mvp/config.py`: configuration constants and environment handling
- `scripts/run_local.py`: local simulator entry point
- `scripts/run_aws.py`: optional AWS Braket runner with safe failure behavior
- `tests/test_grover.py`: regression tests for correctness and local execution
- `notebooks/grover_walkthrough.ipynb`: educational notebook for step-by-step learning

## Installation

Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

On Windows:

```powershell
python -m venv .venv
.venv\Scripts\activate
```

Then install dependencies:

```bash
pip install -r requirements.txt
```

## Run locally

```bash
python scripts/run_local.py
```

You should see results similar to:

```text
Circuit:
  |00> --H--@--H--X--@--X--H----
... 
Shots: 1000
Measurement counts:
11: 960
00: 14
01: 13
10: 13
Most likely state: 11
Experiment succeeded: True
```

Exact numbers vary because measurement is probabilistic.

## Run tests

```bash
pytest
```

## Run on Amazon Braket

This project supports optional AWS execution through Amazon Braket.

### Prerequisites

- AWS account
- IAM permissions for Braket
- AWS credentials configured via AWS CLI or environment variables
- Amazon Braket enabled in the chosen region
- S3 bucket if your account or device configuration requires one

### Example configuration

```bash
export AWS_REGION=us-east-1
export BRAKET_DEVICE_ARN="arn:aws:braket:us-east-1:123456789012:device/qpu/oqc/Lucy"
export BRAKET_S3_BUCKET="my-braket-bucket"
```

Then run:

```bash
python scripts/run_aws.py
```

This script intentionally fails safely when configuration is missing. It does not automatically submit expensive QPU jobs. Use local simulation first.

## Local Simulator vs AWS Simulator vs QPU

| Backend | Cost | Speed | Noise | Hardware requirement | Best use case |
| --- | --- | --- | --- | --- | --- |
| Local Simulator | Free | Very fast | Idealized | None | Learning and local testing |
| AWS Managed Simulator | Low cost | Fast | Low noise | AWS account | Cloud-side validation |
| Real QPU | Potentially expensive | Slower | Real device noise | AWS account + device access | Hardware experiments |

## How the code maps to the algorithm

```text
prepare_superposition()
        ↓
apply_oracle()
        ↓
apply_diffusion()
        ↓
measurement
```

- `prepare_superposition`: creates an equal superposition of all basis states.
- `apply_oracle`: marks the target state by applying a phase flip to it.
- `apply_diffusion`: reflects amplitudes around their average, boosting the marked state.
- `measurement`: reads out the final bitstring.

## Expected result

For this 2-qubit search space, the target state `11` should dominate the distribution after Grover amplification. The exact counts vary, but the marked state should be the most likely outcome by a large margin.

## Limitations

- This is a tiny 2-qubit toy problem.
- It does not demonstrate practical quantum advantage.
- Local simulation is idealized and does not model real device noise.
- Real QPUs have error, decoherence, and calibration effects.
- Larger Grover circuits require more careful oracle design.

## Next experiments

1. Change the target state from `11` to another basis state.
2. Expand the search to 3 qubits.
3. Build a generalized oracle for arbitrary marked states.
4. Add a noisy simulator to compare ideal and noisy results.
5. Compare ideal local simulation with AWS simulator or QPU execution.
6. Track fidelity and success probability across multiple shots.
7. Add circuit visualization.
8. Explore other quantum algorithms such as Deutsch-Jozsa, Bernstein-Vazirani, QAOA, or VQE.

This repository is an educational MVP for learning how quantum algorithms are implemented, simulated, tested, and prepared for execution using Amazon Braket.
