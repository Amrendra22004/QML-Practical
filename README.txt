QUANTUM COMPUTING PRACTICALS — PYTHON FILES
===========================================

These 10 practical programs are based on the practical list in the supplied
course-outline image. Google Cirq is used for the main implementations.
Practical 10 compares Cirq with Qiskit Aer.

FILES
-----
01_basic_quantum_circuits.py
02_bloch_sphere.py
03_superposition_entanglement.py
04_quantum_teleportation.py
05_deutsch_jozsa.py
06_grovers_search.py
07_quantum_fourier_transform.py
08_qaoa_maxcut.py
09_quantum_random_number_generator.py
10_platform_comparison.py

INSTALLATION
------------
Recommended: Python 3.10 or 3.11 in a virtual environment.

Windows:
  py -m venv .venv
  .venv\Scripts\activate
  python -m pip install --upgrade pip
  pip install -r requirements.txt

Run an individual practical:
  python 01_basic_quantum_circuits.py

Run all programs one by one using the filenames above.

NOTES
-----
* Practical 2 opens a Matplotlib window.
* Practical 5: change FUNCTION_TYPE to "constant" or "balanced".
* Practical 6 searches for the marked state "10".
* Practical 8 uses a small parameter grid search for a 3-node Max-Cut demo.
* Practical 9 uses a simulator. For genuine physical quantum randomness,
  execute a circuit on supported quantum hardware.
* Practical 10 compares local simulators, not real quantum hardware.
* Simulation timing varies by computer, Python version, and package version.
