# Quantum half-adder

Add two single bits with four qubits. Run locally on macOS or Linux with Python 3.11 or 3.12. No IBM account is needed for simulation.

## Quick start

From the extracted quantum-adder directory, run

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python addition.py 1 1
python addition.py 0 1 --shots 128
python -m unittest -v
```

The program prints the circuit, measurement counts and most frequent result. Each shot repeats the circuit once. For 1 + 1 the ideal simulator returns `{'10': 1024}`.

## Read the output

Qubits 0 and 1 hold the inputs. Two CNOT gates write their XOR to qubit 2. A Toffoli gate writes their AND to qubit 3. Qiskit displays the carry on the left and the sum bit on the right.

| A | B | Binary | Decimal |
|---|---|---|---|
| 0 | 0 | 00 | 0 |
| 0 | 1 | 01 | 1 |
| 1 | 0 | 01 | 1 |
| 1 | 1 | 10 | 2 |

## Optional IBM hardware run

Create an instance and API key on [IBM Quantum Platform](https://quantum.cloud.ibm.com/). Check your plan and quota before submitting. To select a particular instance, set IBM_QUANTUM_INSTANCE to its CRN in your shell.

```bash
python -m pip install qiskit-ibm-runtime==0.52.1
python addition.py 1 1 --hardware --shots 1024
```

Enter the key at the hidden prompt, or supply it through IBM_QUANTUM_TOKEN. Keep it out of source control. The script selects a processor, compiles the circuit and submits a job. Save the job ID to track it in IBM Workloads. Queue times vary and physical noise may produce other bit strings. Tests only use the simulator.
