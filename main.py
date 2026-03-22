import pennylane as qml
import numpy as np
import matplotlib.pyplot as plt

#Device: 2 qubit simulator
dev = qml.device("default.qubit", wires=2)

#exercise 1 - bell state entaglement
@qml.qnode(dev)
def bell_state():
    qml.Hadamard(wires=0)     #superposition on qubit 0
    qml.CNOT(wires=[0, 1])     #entangle qubit 0 and 1
    return qml.probs(wires=[0, 1])

#exercise 2 - Grover's search
@qml.qnode(dev)
def grover_search():
        # Initialize uniform superposition
    qml.Hadamard(wires=0)
    qml.Hadamard(wires=1)
    # Oracle: marks |11>
    qml.CZ(wires=[0, 1])
    # Diffusion operator
    qml.Hadamard(wires=0)
    qml.Hadamard(wires=1)
    qml.PauliZ(wires=0)
    qml.PauliZ(wires=1)
    qml.CZ(wires=[0, 1])
    qml.Hadamard(wires=0)
    qml.Hadamard(wires=1)
    return qml.probs(wires=[0, 1])

if __name__ == "__main__":
    states = ["|00>", "|01>", "|10>", "|11>"]

    fig, axes = plt.subplots(1, 2, figsize=(10, 4))

    bell = bell_state()
    axes[0].bar(states, bell)
    axes[0].set_title("Bell State (50/50 entanglement)")
    axes[0].set_ylabel("Probability")

    grover = grover_search()
    axes[1].bar(states, grover)
    axes[1].set_title("Grover's Search (target: |11>)")
    axes[1].set_ylabel("Probability")

    plt.tight_layout()
    plt.savefig("results.png", dpi=150)
    print("Bell state probabilities:", dict(zip(states, bell)))
    print("Grover probabilities:    ", dict(zip(states, grover)))
    print("Saved: results.png")
