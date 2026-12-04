"""
Practical 4: Simulate quantum teleportation with an entangled pair.
This uses two simulation stages to model Alice's classical message and
Bob's conditional corrections transparently.
Run: python 04_quantum_teleportation.py
"""
import cirq
import numpy as np

q0, q1, q2 = cirq.LineQubit.range(3)
sim = cirq.Simulator()

# Prepare an arbitrary input state |psi> on q0.
theta, phi = 1.1, 0.7
prepare = cirq.Circuit(cirq.ry(theta)(q0), cirq.rz(phi)(q0))
initial_state = sim.simulate(prepare, qubit_order=[q0]).final_state_vector
print("Input state amplitudes:", initial_state)

# Alice (q0) and Bob (q2) share a Bell pair (q1, q2).
protocol = cirq.Circuit(
    cirq.ry(theta)(q0), cirq.rz(phi)(q0),
    cirq.H(q1), cirq.CNOT(q1, q2),
    cirq.CNOT(q0, q1), cirq.H(q0),
    cirq.measure(q0, key="alice_0"),
    cirq.measure(q1, key="alice_1"),
)

# Run once; read Alice's two classical bits.
result = sim.run(protocol)
m0 = int(result.measurements["alice_0"][0][0])
m1 = int(result.measurements["alice_1"][0][0])
print(f"Alice sends classical bits: {m0}{m1}")

# Bob applies X if the second bit is 1, and Z if the first bit is 1.
bob = cirq.Circuit()
if m1:
    bob.append(cirq.X(q2))
if m0:
    bob.append(cirq.Z(q2))
bob.append(cirq.measure(q2, key="bob"))
print("Bob's correction circuit:\n", bob)
print("Bob's measured result:", sim.run(bob, repetitions=1000).histogram(key="bob"))

# Verify by comparing the corrected state with the original state up to global phase.
# Re-run the protocol without measurements to obtain the pre-correction state,
# then project onto the measured branch.
unitary_protocol = cirq.Circuit(
    cirq.ry(theta)(q0), cirq.rz(phi)(q0),
    cirq.H(q1), cirq.CNOT(q1, q2),
    cirq.CNOT(q0, q1), cirq.H(q0),
)
state = sim.simulate(unitary_protocol, qubit_order=[q0, q1, q2]).final_state_vector
branch = state.reshape(2, 2, 2)[m0, m1, :]
if np.linalg.norm(branch) > 0:
    branch = branch / np.linalg.norm(branch)
    if m1:
        branch = cirq.unitary(cirq.X).dot(branch)
    if m0:
        branch = cirq.unitary(cirq.Z).dot(branch)
    overlap = abs(np.vdot(initial_state, branch))
    print(f"State-transfer fidelity (ideal branch): {overlap**2:.6f}")
