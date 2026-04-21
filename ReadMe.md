# Robust Qubit Control under Crosstalk Noise

## Overview

This project develops a numerical framework for robust quantum control in a one-dimensional chain of interacting qubits subject to crosstalk noise.

The goal is to optimise control parameters to implement a target multi-qubit gate while minimising average gate infidelity across an ensemble of noise realisations.

This serves as a first-stage investigation into noise-resilient quantum control under realistic hardware constraints.

---

## Key Features

- Construction of system, control, and parasitic (crosstalk) Hamiltonians  
- Trotterised time evolution of multi-qubit systems  
- Noise-averaged gate fidelity optimisation  
- Gradient-based optimisation using L-BFGS-B  
- Analysis of optimisation variability due to non-convex landscapes  

---

## Physical Model

The total Hamiltonian is:

H = H_system + H_control + H_parasitic


- **System Hamiltonian**: nearest-neighbour ZZ interactions  
- **Control Hamiltonian**: local X and Y drives with optimised amplitudes  
- **Parasitic Hamiltonian**: stochastic crosstalk interactions  

Time evolution is approximated using a **first-order Trotter decomposition**.

---

## Optimisation

We minimise the **average gate infidelity**:

I = 1 - (1/M) * Σ_s | Tr(U_s^† U_target) / 2^n |^2


Where:
- `M` = number of noise samples  
- `U_s` = noisy evolution operator  
- `U_target` = desired quantum gate  
- `n` = number of qubits  

**Optimisation setup:**
- Optimiser: **L-BFGS-B**
- Parameters: static control amplitudes `x_j`, `y_j`
- Objective: minimise infidelity across noise realisations

---

## Key Observation

The optimisation landscape is **non-convex**, leading to:

- Sensitivity to initialisation  
- Convergence to different local minima  
- Variability in final infidelity  

---

## Results

- Demonstrated robust gate optimisation for a 3-qubit system  
- Achieved ~**99.24% average fidelity**  
- Observed a **bimodal distribution** of outcomes due to local minima  

---

## Limitations

- Static (time-independent) control pulses  
- Dense matrix simulation limits scalability (O(2^n))  
- First-order Trotter approximation introduces error  
- Unbounded optimisation may cause numerical instability  
- Simplified noise model  

---

## Future Work

- Time-dependent (piecewise) control pulses  
- Bounded and regularised optimisation  
- Higher-order or adaptive time evolution methods  
- Tensor network methods (MPS/MPO) for scalability  
- SVD truncation to control computational complexity  
- More realistic noise models  

---

## Project Structure
hamiltonians.py # System, control, and noise Hamiltonians
trotter_evolution.py # Time evolution via Trotter decomposition
infidelity.py # Infidelity calculation
optimiser.py # Optimisation routine (L-BFGS-B)
target_operator.py # Target gate construction
main.py # End-to-end pipeline


---

## Installation

```bash
pip install numpy scipy matplotlib

Reference

This project was inspired by:

Nguyen H. Le, Florian Mintert, and Eran Ginossar
“Mitigating many-body quantum crosstalk with tensor-network robust control” (2026)