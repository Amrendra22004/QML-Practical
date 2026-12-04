"""
Practical 7: Three-qubit Quantum Fourier Transform (QFT).
Run: python 07_quantum_fourier_transform.py
"""
import cirq
import numpy as np

qubits = cirq.LineQubit.range(3)
circuit = cirq.Circuit()

# Prepare a non-trivial computational-basis input |101>.
circuit.append(cirq.X(qubits[0]))
circuit.append(cirq.X(qubits[2]))

# QFT circuit (controlled phase rotations and final swaps).
n = len(qubits)
for j in range(n):
    circuit.append(cirq.H(qubits[j]))
    for k in range(j + 1, n):
        angle = np.pi / (2 ** (k - j))
        circuit.append(cirq.CZPowGate(exponent=angle / np.pi)(qubits[k], qubits[j]))

for i in range(n // 2):
    circuit.append(cirq.SWAP(qubits[i], qubits[n - 1 - i]))

print("QFT circuit:\n", circuit)
state = cirq.Simulator().simulate(circuit, qubit_order=qubits).final_state_vector
print("\nOutput statevector:")
for index, amplitude in enumerate(state):
    print(f"|{index:03b}>: {amplitude.real:+.4f}{amplitude.imag:+.4f}j")
