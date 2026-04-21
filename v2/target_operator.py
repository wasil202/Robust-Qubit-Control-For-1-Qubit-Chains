import numpy as np
# the global bit flip, X, gate is the target.


def build_global_x_target_operator(n):
    """
    Build the global X gate: X ⊗ X ⊗ ... ⊗ X (n times)
    
    Parameters:
        n (int): number of qubits
    
    Returns:
        U (ndarray): (2^n x 2^n) unitary matrix
    """
    
    # Pauli X
    X = np.array([[0, 1],
                  [1, 0]], dtype=complex)
    
    # Start with first X
    U = X.copy() # copy of bit flip gate, original not altered.
    
    # Tensor product n times
    for _ in range(n - 1): # adding n-1 more copies of the gate, already have 1 (single X)
        U = np.kron(U, X) # kroneker product, ie just the tensor product.
    
    return U

