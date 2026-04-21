import numpy as np
from scipy.linalg import expm

def trotter_time_evolution(H_sys, H_c, H_p, num_steps):
    """
    Perform Trotter time evolution with T = 1.

    Parameters:
        H_sys (ndarray): system Hamiltonian
        H_c   (ndarray): control Hamiltonian
        H_p   (ndarray): parasitic (crosstalk) Hamiltonian
        num_steps (int): number of Trotter steps

    Returns:
        U (ndarray): final unitary operator
    """

    # total time fixed to 1
    dt = 1.0 / num_steps

    dim = H_sys.shape[0]

    # start with identity
    U = np.eye(dim, dtype=complex)

    # precompute exponentials
    U_sys = expm(-1j * H_sys * dt)
    U_c   = expm(-1j * H_c   * dt)
    U_p   = expm(-1j * H_p   * dt)

    # trotter loop
    for _ in range(num_steps): # use _ as the variable does not matter, just looping the matrix multiplication
        U_step = U_sys @ U_c @ U_p
        U = U_step @ U

    return U