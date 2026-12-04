"""
Practical 10: Compare a simple circuit on Google Cirq and IBM Qiskit Aer.
Run: python 10_platform_comparison.py
Requires cirq-core, qiskit and qiskit-aer.
"""
import time
import cirq

SHOTS = 2000

# Same Bell-state experiment in Cirq.
c0, c1 = cirq.LineQubit.range(2)
cirq_circuit = cirq.Circuit(
    cirq.H(c0), cirq.CNOT(c0, c1), cirq.measure(c0, c1, key="m")
)
start = time.perf_counter()
cirq_result = cirq.Simulator().run(cirq_circuit, repetitions=SHOTS)
cirq_seconds = time.perf_counter() - start
cirq_counts = cirq_result.histogram(key="m")
print("CIRQ counts:", cirq_counts)
print("Cirq simulator elapsed time (seconds):", round(cirq_seconds, 6))

# Same Bell-state experiment in Qiskit Aer.
try:
    from qiskit import QuantumCircuit, transpile
    from qiskit_aer import AerSimulator

    qc = QuantumCircuit(2, 2)
    qc.h(0)
    qc.cx(0, 1)
    qc.measure([0, 1], [0, 1])

    backend = AerSimulator()
    start = time.perf_counter()
    compiled = transpile(qc, backend)
    qiskit_result = backend.run(compiled, shots=SHOTS).result()
    qiskit_seconds = time.perf_counter() - start
    qiskit_counts = qiskit_result.get_counts()
    print("\nQISKIT circuit:\n", qc)
    print("Qiskit Aer counts:", qiskit_counts)
    print("Qiskit Aer elapsed time (seconds):", round(qiskit_seconds, 6))
    print("\nBoth ideal simulators should produce mostly 00 and 11.")
    print("Timing is machine- and version-dependent; it is not a hardware benchmark.")
except ImportError:
    print("\nQiskit Aer is not installed. Install it with:")
    print("pip install qiskit qiskit-aer")
