import sys
from Bio.Seq import Seq

with open(sys.argv[1]) as file:
    s, t = Seq(file.read()).split()

print(sum(a != b for a, b in zip(s, t)))
