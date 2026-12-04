"""
Practical 1: Basic quantum circuits and single-qubit gates using Google Cirq.
Run: python 01_basic_quantum_circuits.py
"""
import cirq

q = cirq.LineQubit(0)

circuit = cirq.Circuit(
    cirq.H(q),          # Hadamard: creates superposition
    cirq.S(q),          # Phase gate
    cirq.T(q),          # T gate
    cirq.rx(0.5)(q),    # Rotation around X axis
    cirq.ry(0.7)(q),    # Rotation around Y axis
    cirq.rz(0.3)(q),    # Rotation around Z axis
    cirq.measure(q, key="result"),
)

print("Circuit:")
print(circuit)
simulator = cirq.Simulator()
result = simulator.run(circuit, repetitions=1000)
print("\nMeasurement counts:")
print(result.histogram(key="result"))
