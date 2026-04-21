# Functions to create Hamiltonians.
# Go up to n Qubit systems and build the full matrix. Not always going to being computationally useful.

# Create control Hamiltonian, system Hamiltonian and parasitic interactions.

import numpy as np

def build_zz_hamiltonian(n, J=1.0):
    """
    Build H = sum_{j=1}^{n-1} J * Z_j Z_{j+1}
    for n qubits as a full dense matrix.
    
    Parameters:
        n (int): number of qubits (<=10 recommended)
        J (float): coupling strength (default = 1)
    
    Returns:
        H (ndarray): (2^n x 2^n) Hamiltonian matrix
    """
    
    # Pauli Z and Identity matricies
    Z = np.array([[1, 0],
                  [0, -1]], dtype=complex)
    I = np.eye(2, dtype=complex)
    
    dim = 2**n
    H_physical = np.zeros((dim, dim), dtype=complex)
    
    # Loop over nearest-neighbour pairs
    for j in range(n - 1):
        ops = []
        
        for k in range(n):
            if k == j or k == j + 1:
                ops.append(Z)
            else:
                ops.append(I)
        
        # Build tensor product
        term = ops[0]
        for op in ops[1:]:
            term = np.kron(term, op)
        
        H_physical += J * term
    
    return H_physical # only need to do this once


# H = build_zz_hamiltonian(3)
# print(H.shape)  # (8, 8)


# parasitic crosswalk interactions Hamiltonian has couplings which are random.
# we set them to random but fixed values for the samples we use to simulate noise.
# after we optimise we will run this again but on a larger sample.


def generate_crosstalk_couplings(n, sample_size, Jmax=0.1):
    """
    Generate random crosstalk couplings.

    Returns:
        couplings_list: list of length sample_size
        Each element is an array of shape (n-1, 3):
            [ [Jx_1, Jy_1, Jz_1],
              [Jx_2, Jy_2, Jz_2],
              ...
            ]
    """
    
    couplings_list = []

    for _ in range(sample_size):
        # (n-1) pairs, each with (Jx, Jy, Jz)
        couplings = np.random.uniform(-Jmax, Jmax, size=(n-1, 3))
        couplings_list.append(couplings)

    return couplings_list




# we can later use a for i in range loop to generate a new Hamiltonian for each of the samples and use the fixed random couplings geenrated.
def build_crosstalk_hamiltonian_from_couplings(n, couplings_list, sample_index):
    """
    Build H_p from a selected sample of couplings.

    Parameters:
        n (int): number of qubits
        couplings_list (list): list of coupling arrays
        sample_index (int): which sample to use

    Returns:
        Hp (ndarray): (2^n x 2^n) Hamiltonian
    """

    # Select the desired sample
    couplings = couplings_list[sample_index]

    X = np.array([[0, 1],
                  [1, 0]], dtype=complex)

    Y = np.array([[0, -1j],
                  [1j, 0]], dtype=complex)

    Z = np.array([[1, 0],
                  [0, -1]], dtype=complex)

    I = np.eye(2, dtype=complex)

    dim = 2**n
    Hp = np.zeros((dim, dim), dtype=complex)

    for j in range(n - 1):
        Jx, Jy, Jz = couplings[j]

        for J, op in [(Jx, X), (Jy, Y), (Jz, Z)]:

            ops = []
            for k in range(n):
                if k == j or k == j + 1:
                    ops.append(op)
                else:
                    ops.append(I)

            term = ops[0]
            for o in ops[1:]:
                term = np.kron(term, o)

            Hp += J * term

    return Hp


# generating the initial control parameters of the control hamiltonian
# note these are usually piece wise functions, this is something to optimise later.

def generate_initial_control_params(n, scale=0.01):
    """
    Generate initial control parameters.

    Returns:
        params: array of shape (n, 2)
                params[j,0] = x_j
                params[j,1] = y_j
    """
    params = np.random.uniform(-scale, scale, size=(n, 2))
    return params


# function to build the control Hamiltonian.
# note that 



def build_control_hamiltonian_from_params(n, params):
    """
    Build control Hamiltonian:
        Hc = sum_j (x_j X_j + y_j Y_j)

    Parameters:
        n (int): number of qubits
        params (ndarray): shape (n,2) → [x_j, y_j]

    Returns:
        Hc (ndarray): (2^n x 2^n)
    """

    X = np.array([[0, 1],
                  [1, 0]], dtype=complex)

    Y = np.array([[0, -1j],
                  [1j, 0]], dtype=complex)

    I = np.eye(2, dtype=complex)

    dim = 2**n
    Hc = np.zeros((dim, dim), dtype=complex)

    for j in range(n):
        x_j, y_j = params[j]

        for coeff, op in [(x_j, X), (y_j, Y)]:

            ops = []
            for k in range(n):
                if k == j:
                    ops.append(op)
                else:
                    ops.append(I)

            term = ops[0]
            for o in ops[1:]:
                term = np.kron(term, o)

            Hc += coeff * term

    return Hc





