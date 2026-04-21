from scipy.optimize import minimize
import numpy as np

from v2.hamiltonians import build_zz_hamiltonian, generate_crosstalk_couplings, generate_initial_control_params, build_control_hamiltonian_from_params, build_crosstalk_hamiltonian_from_couplings
from v2.trotter_evolution import trotter_time_evolution
from v2.infidelity import compute_average_infidelity




def infidelity_objective(params, H_sys, UT, n, num_steps, couplings_list):
    """
    Takes control parameters → returns average infidelity
    """

    # Build control Hamiltonian
    H_c = build_control_hamiltonian_from_params(n, params)

    U_list = []

    M = len(couplings_list)

    # Loop over fixed ensemble
    for s in range(M):
        H_p = build_crosstalk_hamiltonian_from_couplings(n, couplings_list, s)
        U = trotter_time_evolution(H_sys, H_c, H_p, num_steps)
        U_list.append(U)

    # Use your existing function
    return compute_average_infidelity(U_list, UT, n)




def optimise_control_parameters(initial_params, H_sys, UT, n,
                                num_steps, couplings_list,
                                max_iter=30): # usually max iterations set to 100 but 
                                # we weaken it and set to 5 as this method is for larger systems where the method would be less accurate
    """
    Optimise control parameters to minimise infidelity.
    """

    initial_params = np.asarray(initial_params)
    shape = initial_params.shape

    # Flatten for optimiser
    x0 = initial_params.flatten()

    def objective(flat_params):
        params = flat_params.reshape(shape)
        return infidelity_objective(params, H_sys, UT, n, num_steps, couplings_list)

    result = minimize(
        objective,
        x0,
        method="L-BFGS-B",
        options={"maxiter": max_iter}
    )

    # Reshape back to (n, 2)
    optimised_params = result.x.reshape(shape)

    return optimised_params