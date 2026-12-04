"""
Practical 2: Visualise qubit states and rotations on the Bloch sphere.
Run: python 02_bloch_sphere.py
Requires matplotlib.
"""
import cirq
import numpy as np
import matplotlib.pyplot as plt

q = cirq.LineQubit(0)
states = {
    "|0>": cirq.Circuit(),
    "|1>": cirq.Circuit(cirq.X(q)),
    "|+>": cirq.Circuit(cirq.H(q)),
    "Rotated state": cirq.Circuit(cirq.ry(np.pi / 3)(q), cirq.rz(np.pi / 4)(q)),
}

def bloch_vector(state):
    a, b = state
    x = 2 * np.real(np.conj(a) * b)
    y = 2 * np.imag(np.conj(a) * b)
    z = abs(a)**2 - abs(b)**2
    return np.array([x, y, z], dtype=float)

fig = plt.figure(figsize=(8, 7))
ax = fig.add_subplot(111, projection="3d")
u = np.linspace(0, 2*np.pi, 60)
v = np.linspace(0, np.pi, 30)
xs = np.outer(np.cos(u), np.sin(v))
ys = np.outer(np.sin(u), np.sin(v))
zs = np.outer(np.ones_like(u), np.cos(v))
ax.plot_wireframe(xs, ys, zs, color="lightgray", linewidth=0.5, alpha=0.5)

sim = cirq.Simulator()
for label, circuit in states.items():
    state = sim.simulate(circuit, qubit_order=[q]).final_state_vector
    vec = bloch_vector(state)
    ax.quiver(0, 0, 0, *vec, arrow_length_ratio=0.12, linewidth=2, label=label)

ax.set(xlim=(-1,1), ylim=(-1,1), zlim=(-1,1),
       xlabel="X", ylabel="Y", zlabel="Z", title="Qubit states on the Bloch sphere")
ax.legend()
plt.tight_layout()
plt.show()
