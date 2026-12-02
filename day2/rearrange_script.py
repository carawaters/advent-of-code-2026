import numpy as np
from sys import argv

instr_path = argv[1]

file_name = instr_path.split('/')[-1]

instr = np.loadtxt(instr_path, dtype=str)
instr = list(instr.item())

instr_arr = np.array(instr)
labels, counts = np.unique(instr_arr, return_counts=True)

dict_counts = dict(zip(labels, counts))

rearranged = []

for label in dict_counts.keys():
    # Append the label to the rearranged list as many times as it appears in the original instruction path
    for _ in range(dict_counts[label]):
        rearranged.append(label)
        
rearranged.sort(key=lambda x: 'rvbgyo'.index(x)) # Rearrange to give longest path

rearranged_str = ''.join(rearranged)

print(f"Rearranged instruction path:\n{rearranged_str}")
np.savetxt('day2/data/rearranged_'+file_name, [rearranged_str], fmt='%s')