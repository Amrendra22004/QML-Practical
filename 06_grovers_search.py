"""
Practical 6: Grover search on two qubits (four possible states).
Target state is |10> in the displayed q0,q1 bit order.
Run: python 06_grovers_search.py
"""
import cirq

q0, q1 = cirq.LineQubit.range(2)
target = "10"

def oracle():
    # Cirq's qubit order is q0,q1. For target 10, flip q1 so CZ marks 11.
    ops = []
    if target[0] == "0": ops.append(cirq.X(q0))
    if target[1] == "0": ops.append(cirq.X(q1))
    ops.append(cirq.CZ(q0, q1))
    if target[0] == "0": ops.append(cirq.X(q0))
    if target[1] == "0": ops.append(cirq.X(q1))
    return ops

def diffuser():
    return [
        cirq.H.on_each(q0, q1), cirq.X.on_each(q0, q1),
        cirq.CZ(q0, q1),
        cirq.X.on_each(q0, q1), cirq.H.on_each(q0, q1)
    ]

circuit = cirq.Circuit()
circuit.append(cirq.H.on_each(q0, q1))
circuit.append(oracle())
circuit.append(diffuser())
circuit.append(cirq.measure(q0, q1, key="result"))

print("Grover circuit:\n", circuit)
result = cirq.Simulator().run(circuit, repetitions=1000)
counts = result.histogram(key="result")
print("Counts:", counts)
print("Most frequent state:", format(max(counts, key=counts.get), "02b"))
print("For N=4, one Grover iteration ideally finds the marked state.")
