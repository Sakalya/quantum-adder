"""One-bit reversible half-adder. Local simulation is the default."""
import argparse
import os
from getpass import getpass


def build(a, b):
    if a not in (0, 1) or b not in (0, 1):
        raise ValueError("Each input must be 0 or 1")
    from qiskit import QuantumCircuit
    circuit = QuantumCircuit(4, 2)
    if a:
        circuit.x(0)
    if b:
        circuit.x(1)
    circuit.cx(0, 2)
    circuit.cx(1, 2)
    circuit.ccx(0, 1, 3)
    circuit.measure([2, 3], [0, 1])
    return circuit


def simulate(circuit, shots):
    from qiskit_aer import AerSimulator
    return AerSimulator().run(circuit, shots=shots).result().get_counts()


def hardware(circuit, shots):
    from qiskit.transpiler import generate_preset_pass_manager
    from qiskit_ibm_runtime import QiskitRuntimeService, Sampler
    service = QiskitRuntimeService(
        channel="ibm_quantum_platform",
        token=os.getenv("IBM_QUANTUM_TOKEN") or getpass("IBM API key: "),
        instance=os.getenv("IBM_QUANTUM_INSTANCE"),
    )
    backend = service.least_busy(operational=True, simulator=False, min_num_qubits=4)
    print("Processor:", backend.name)
    compiled = generate_preset_pass_manager(backend=backend, optimization_level=1).run(circuit)
    job = Sampler(mode=backend).run([compiled], shots=shots)
    print("Job ID:", job.job_id(), flush=True)
    return job.result()[0].data.c.get_counts()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("a", "b"):
        parser.add_argument(name, type=int, choices=[0, 1])
    parser.add_argument("--shots", type=int, default=1024)
    parser.add_argument("--hardware", action="store_true", help="Submit to IBM Quantum")
    args = parser.parse_args()
    if args.shots < 1:
        parser.error("shots must be positive")
    circuit = build(args.a, args.b)
    print(circuit.draw(output="text"))
    run = hardware if args.hardware else simulate
    counts = run(circuit, args.shots)
    print("Measurements:", counts)
    best = max(counts, key=counts.get)
    print("Most frequent result:", best, "=", int(best, 2))


if __name__ == "__main__":
    main()
