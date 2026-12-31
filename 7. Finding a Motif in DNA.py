import sys
from Bio.Seq import Seq

with open(sys.argv[1]) as file:
    s, t = Seq(file.read()).split()

positions = []
start = s.find(t)

# repeats as long as a match was found.
while start != -1:
    positions.append(start + 1)
    start = s.find(t, start + 1)

print(*positions)
