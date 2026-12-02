import numpy as np
from sys import argv

instr_path = argv[1]

string_path = list('oygbvroygbv')
instr = np.loadtxt(instr_path, dtype=str)

instr = list(instr.item())

counter = 0

for i in range(len(instr)):
    
    if len(string_path) < 7:
        string_path = string_path + list('roygbv')
        
    match = False
    
    while not match:
        print(string_path, counter)
        popped = string_path.pop(0)
        counter += 1
        if popped == instr[i]:
            match = True
    
print(f"Number of steps to reach the end of the instruction path: {counter}")