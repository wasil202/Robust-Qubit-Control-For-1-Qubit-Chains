import numpy as np




def compute_average_infidelity(U_list, UT, n):
    """
    Compute average infidelity over an ensemble of unitaries.

    χ̄ = 1 - (1/M) Σ | Tr(U_s^† U_T) / 2^n |^2

    Parameters:
        U_list (list or array): list of U matrices [U^(1), ..., U^(M)]
        UT (ndarray): target unitary
        n (int): number of qubits

    Returns:
        avg_infidelity (float)
    """

    M = len(U_list)
    dim = 2**n

    total_fidelity = 0.0

    for U in U_list:
        # stable trace computation
        overlap = np.vdot(U, UT) / dim
        F = np.abs(overlap)**2

        total_fidelity += F

    avg_fidelity = total_fidelity / M
    avg_infidelity = 1 - avg_fidelity

    return avg_infidelity