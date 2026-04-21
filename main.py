import numpy as np
import csv
import matplotlib.pyplot as plt
import os

from v2.hamiltonians import build_zz_hamiltonian, generate_crosstalk_couplings, generate_initial_control_params, build_control_hamiltonian_from_params, build_crosstalk_hamiltonian_from_couplings
from v2.trotter_evolution import trotter_time_evolution
from v2.infidelity import compute_average_infidelity
from v2.target_operator import build_global_x_target_operator
from v2.optimiser import infidelity_objective, optimise_control_parameters


#set number of qubits
n = 3 # blows up for n >= 4 as multiplying lots of large matricies
sample_size = int(2 * n * 9) # how many different noise situations we consider, ie how many different parasetic hamiltonians
number_of_time_steps = 100 # time is set to 1 so increase value to reduce time steps in trotter evolution


U_target = build_global_x_target_operator(n) # the target matrix, ie the perfect gate we want to implement

System_Hamiltonian = build_zz_hamiltonian(n)
parasitic_couplings_arrays = generate_crosstalk_couplings(n, sample_size) # note variation in noise set to 0.1 by default

number_of_times_we_optimise_control_parameters  = 10

'''
Parasitic couplings will stay fixed for the samples that are being considered
When the final optimisation is evaluated then we evaluate on a larger sample so we need a new array of parasitic couplings.
'''


# Initial control Hamiltonian parameters
initial_control_params = generate_initial_control_params(n)

# Building the Total Hamiltonian 

optimised_control_parameters_array = [] # will save the optimised parameters to these steps
array_of_evolved_U = []
infidelities_of_U = []

# below loop runs for each of the samples.
# i indicates which sample number we are looking at



for w in range (number_of_times_we_optimise_control_parameters):
    array_of_evolved_U = [] # ensures the U are reset for each new set of optimisation parameters

    for i in range (sample_size):
        # Build the system Hamiltonian
        if w == 0:
            # means we are in the first loop of the control so the control Hamiltonian is made of intial parameters
            Control_Parameters = initial_control_params
            Control_Hamiltonian = build_control_hamiltonian_from_params(n, initial_control_params)
        else:
            # take the control parameters that are appended to the control list
            # won't run on first loop but will run everytime afterwards
            Control_Parameters = optimised_control_parameters_array[w-1]
            Control_Hamiltonian = build_control_hamiltonian_from_params(n, optimised_control_parameters_array[w-1]) # as array is empty on first run

        Parasitic_Hamiltonian = build_crosstalk_hamiltonian_from_couplings(n, parasitic_couplings_arrays, i)

        #System_Hamiltonian already defined above
        #Total Hamiltonian = System Hamiltonian + Control Hamiltonian + Crosstalk Hamiltonian

        U_evolved = trotter_time_evolution(System_Hamiltonian, Control_Hamiltonian, Parasitic_Hamiltonian, number_of_time_steps)
        array_of_evolved_U.append(U_evolved)
    
    # at end of process we get all the evolved U matricies for the first sample then can calculate the fidelity by inputing the array.
    average_infidelity = compute_average_infidelity(array_of_evolved_U, U_target, n)
    infidelities_of_U.append([w,average_infidelity]) # saves an array with number of iteration and infidelity to an array

    optimised_parameters = optimise_control_parameters(Control_Parameters, System_Hamiltonian, U_target, n, number_of_time_steps, parasitic_couplings_arrays, max_iter=500)
    # note same couplings used during optimisation so it is meaningful
    optimised_control_parameters_array.append(optimised_parameters)

    print("optimised once") # just shows the program is running

    


# Evaluating how well these new pulse parameters perform, what is the fidelity from these new parameters


verification_sample_size = sample_size * 5
verification_parasitic_couplings_arrays = generate_crosstalk_couplings(n, verification_sample_size)
final_optimised_control_parameters_array = optimised_control_parameters_array[-1] # taking final set of values, last ones added

# now we will test these on 5 times the original samples and measure the fideltiy.

array_of_validation_U_matricies = []


for i in range (verification_sample_size):
        Control_Parameters = final_optimised_control_parameters_array
        Control_Hamiltonian = build_control_hamiltonian_from_params(n, Control_Parameters) 

        Parasitic_Hamiltonian = build_crosstalk_hamiltonian_from_couplings(n, verification_parasitic_couplings_arrays, i)

        #System_Hamiltonian already defined above
        #Total Hamiltonian = System Hamiltonian + Control Hamiltonian + Crosstalk Hamiltonian

        U_evolved = trotter_time_evolution(System_Hamiltonian, Control_Hamiltonian, Parasitic_Hamiltonian, number_of_time_steps)
        array_of_validation_U_matricies.append(U_evolved)


average_infidelity = compute_average_infidelity(array_of_validation_U_matricies, U_target, n)

print(f"The average infidelity with these control parameters is {average_infidelity}")





filename = "results.csv"
file_exists = os.path.isfile(filename)

with open(filename, mode='a', newline='') as file:
    writer = csv.writer(file)

    # Write header once
    if not file_exists:
        writer.writerow([
            "n_qubits",
            "time_steps",
            "sample_size",
            "optimisation_loops",
            "final_infidelity"
        ])

    # Write results row
    writer.writerow([
        n,
        number_of_time_steps,
        sample_size,
        number_of_times_we_optimise_control_parameters,
        average_infidelity
    ])