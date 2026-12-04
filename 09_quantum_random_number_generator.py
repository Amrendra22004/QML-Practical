"""
Practical 9: Generate random bits using quantum superposition and measurement.
IMPORTANT: Cirq's local simulator is a software simulator; this demonstrates
the circuit method but is not a certified physical quantum random source.
Run: python 09_quantum_random_number_generator.py
"""
import cirq

NUMBER_OF_BITS = 256
qubits = cirq.LineQubit.range(NUMBER_OF_BITS)
circuit = cirq.Circuit(
    cirq.H.on_each(*qubits),
    cirq.measure(*qubits, key="random_bits")
)

result = cirq.Simulator().run(circuit, repetitions=1)
bits = "".join(str(int(bit)) for bit in result.measurements["random_bits"][0])
print("Generated bit string:")
print(bits)
print("\nNumber of 0s:", bits.count("0"))
print("Number of 1s:", bits.count("1"))
print("Total bits:", len(bits))
