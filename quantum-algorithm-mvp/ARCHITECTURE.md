# Architecture

## Design goals

- minimal
- understandable
- reproducible
- locally testable
- cloud-ready
- low-cost by default

The goal is not to build an enterprise quantum platform. The goal is to create a small project that clearly shows how a quantum algorithm is built, executed, and evaluated.

## High-level architecture

```text
                User

                  |
                  v

          Python scripts
        /               \
       v                 v

 Local execution     AWS execution
       |                 |
       v                 v

 LocalSimulator      AwsDevice
       |                 |
       +--------+--------+
                |
                v

         Grover circuit
                |
                v

        Measurement result
                |
                v

       Result analysis
```

## Core modules

### `grover.py`

This module contains the explicit quantum logic for the Grover search example. It has small functions that map directly to the conceptual algorithm:

- `prepare_superposition()`
- `apply_oracle()`
- `apply_diffusion()`
- `build_grover_circuit()`

The functions are intentionally simple so they can be understood by reading them directly.

### `runner.py`

This module executes the circuit using the local simulator and converts the raw Braket result into a simple human-readable dictionary. It is responsible for:

- running the circuit,
- collecting measurement counts,
- calculating probabilities,
- determining the most likely outcome,
- and evaluating success.

### `config.py`

This module holds the default run parameters and environment-based AWS settings. It keeps the project easy to configure without adding a large framework.

### scripts

The scripts are thin entry points:

- `scripts/run_local.py` runs the local simulation path.
- `scripts/run_aws.py` checks for AWS configuration and executes against a Braket device only when the necessary environment variables are present.

### tests

The test suite verifies the circuit semantics and the local simulation workflow. Tests are intentionally small but meaningful.

## Circuit lifecycle

```text
Problem definition
    ↓
Circuit construction
    ↓
Backend selection
    ↓
Execution
    ↓
Measurement
    ↓
Result parsing
    ↓
Success evaluation
```

The implementation follows that order directly.

## Backend abstraction

The same circuit, once built, can be run against different backends:

- `LocalSimulator` for learning and fast experiments
- `AwsDevice` for optional cloud execution

This separation is useful because the algorithm is independent from the hardware. The core circuit logic stays the same while the execution backend changes.

## Data flow

### Circuit build

Input:

- target state string such as `11`
- qubit count

Output:

- `Circuit` object

### Local execution

Input:

- built circuit
- shot count
- local simulator

Output:

- counts
- normalized probabilities
- most likely state
- success indicator

### AWS execution

Input:

- built circuit
- environment configuration
- Braket device ARN

Output:

- task submission
- result retrieval
- measurement counts

## AWS integration

The AWS execution path is intentionally simple:

```text
local Python process
    ↓
Braket SDK
    ↓
AWS API
    ↓
Braket device
    ↓
task execution
    ↓
result
```

If an S3 destination is configured, the Braket task can store output in a bucket. This is optional and should be configured deliberately.

## Security and cost considerations

- do not commit AWS credentials
- use environment variables or AWS CLI configuration
- never add secrets to Git
- QPU usage can incur cost
- prefer local simulation before cloud execution
- keep the AWS path intentionally fail-safe

## Future architecture

This MVP can evolve into a larger learning environment such as:

```text
Quantum Algorithm Lab
        ↓
Experiment registry
        ↓
Multiple algorithms
        ↓
Multiple backends
        ↓
Noise benchmarking
        ↓
Execution history
        ↓
Optimization layer
```

That future architecture would add tracking, experiment metadata, benchmarking, and optimization, but the present project stays intentionally small and readable.
