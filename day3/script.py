import numpy as np
from sys import argv

data_path = argv[1]
diags = argv[2]

forest = np.loadtxt(data_path, dtype=str, comments=None)
forest = forest.view("U1").reshape(len(forest), -1)

mask = forest == '#'
forest = mask.astype(int)

positions = np.argwhere(forest == 1)

pts = set(map(tuple, positions))

count = 0

for a in pts:
    for b in pts:
        if a == b:
            continue
        
        dx, dy = b[0] - a[0], b[1] - a[1] # a to b is one candidate side of a square
        
        if diags == False:
            if dx != 0:
                continue # keep only horizontal sides (dx = 0)
        
            c = (a[0] - dy, a[1]) # candidate point c
            d = (b[0] - dy, b[1]) # candidate point d
            
        else:
            c = (a[0] - dy, a[1] + dx) # candidate point c
            d = (b[0] - dy, b[1] + dx) # candidate point d
        
        if c in pts and d in pts:
            count += 1 # counts each side

if diags:
    squares = count // 4 # each square is counted four times (as has four sides)
else:
    squares = count // 2 # each square is counted twice (as has two vertical sides)

print(f"Number of squares: {squares}")