"""
Practical 5: Deutsch-Jozsa algorithm for a two-bit input function.
Change FUNCTION_TYPE to "constant" or "balanced".
Run: python 05_deutsch_jozsa.py
"""
import cirq

FUNCTION_TYPE = "balanced"  # "constant" or "balanced"
n = 2
inputs = cirq.LineQubit.range(n)
ancilla = cirq.LineQubit(n)

circuit = cirq.Circuit()
circuit.append(cirq.X(ancilla))
circuit.append(cirq.H.on_each(*inputs, ancilla))
circuit.append(cirq.I.on_each(*inputs))

# Uf: for constant 0, do nothing; for constant 1, flip ancilla.
# For balanced f(x)=x[0], CNOT from the first input to ancilla.
if FUNCTION_TYPE == "constant":
    pass
elif FUNCTION_TYPE == "balanced":
    circuit.append(cirq.CNOT(inputs[0], ancilla))
else:
    raise ValueError("FUNCTION_TYPE must be 'constant' or 'balanced'")

circuit.append(cirq.H.on_each(*inputs))
circuit.append(cirq.measure(*inputs, key="answer"))

print("Deutsch-Jozsa circuit:\n", circuit)
result = cirq.Simulator().run(circuit, repetitions=100)
counts = result.histogram(key="answer")
print("Measurement counts:", counts)
observed = next(iter(counts))
classification = "constant" if observed == 0 else "balanced"
print("Algorithm identifies the function as:", classification)
