"""
Practical 8: A small QAOA example for Max-Cut on a 3-node triangle graph.
A small parameter grid is searched so the program is easy to run.
Run: python 08_qaoa_maxcut.py
"""
import cirq
import numpy as np
from itertools import product

q = cirq.LineQubit.range(3)
edges = [(0, 1), (1, 2), (0, 2)]
sim = cirq.Simulator()

def qaoa_circuit(gamma, beta):
    c = cirq.Circuit(cirq.H.on_each(*q))
    # Cost unitary for each edge, followed by the X-mixer.
    for a, b in edges:
        c.append(cirq.ZZPowGate(exponent=-gamma / np.pi)(q[a], q[b]))
    c.append(cirq.rx(2 * beta).on_each(*q))
    return c

def cut_value(bitstring):
    return sum(bitstring[a] != bitstring[b] for a, b in edges)

best = (-1.0, None, None)
for gamma, beta in product(np.linspace(0, np.pi, 13), np.linspace(0, np.pi/2, 13)):
    state = sim.simulate(qaoa_circuit(gamma, beta), qubit_order=q).final_state_vector
    probabilities = np.abs(state) ** 2
    expected = sum(probabilities[i] * cut_value([(i >> (2-j)) & 1 for j in range(3)])
                   for i in range(8))
    if expected > best[0]:
        best = (expected, gamma, beta)

print("Best grid-search expected cut value:", round(best[0], 4))
print("gamma =", round(best[1], 4), "beta =", round(best[2], 4))
final_circuit = qaoa_circuit(best[1], best[2])
final_circuit.append(cirq.measure(*q, key="bits"))
samples = sim.run(final_circuit, repetitions=2000)
counts = samples.histogram(key="bits")
print("Sample counts:", counts)
print("Maximum possible cut for a triangle is 2.")
