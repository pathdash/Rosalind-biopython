import sys
from Bio import SeqIO

s, t = (record.seq for record in SeqIO.parse(sys.argv[1], "fasta"))

purines = {"A", "G"}
transitions = 0
transversions = 0

for a, b in zip(s, t):
    if a == b:
        continue
    if (a in purines) == (b in purines):
        transitions += 1
    else:
        transversions += 1

print(transitions / transversions)
