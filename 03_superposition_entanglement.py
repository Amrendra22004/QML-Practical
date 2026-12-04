"""
Practical 3: Demonstrate superposition and entanglement.
Run: python 03_superposition_entanglement.py
"""
import cirq

q0, q1 = cirq.LineQubit.range(2)

# Superposition: each qubit has equal probability of 0 or 1.
superposition = cirq.Circuit(
    cirq.H(q0), cirq.H(q1),
    cirq.measure(q0, q1, key="m")
)

# Bell state: an entangled two-qubit state.
entanglement = cirq.Circuit(
    cirq.H(q0),
    cirq.CNOT(q0, q1),
    cirq.measure(q0, q1, key="bell")
)

sim = cirq.Simulator()
print("Superposition circuit:\n", superposition)
print("Superposition counts:", sim.run(superposition, repetitions=1000).histogram(key="m"))
print("\nEntanglement (Bell) circuit:\n", entanglement)
print("Bell-state counts:", sim.run(entanglement, repetitions=1000).histogram(key="bell"))
print("For an ideal Bell state, only 00 and 11 should occur.")
