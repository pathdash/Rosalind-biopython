import sys
from Bio.Seq import Seq

with open(sys.argv[1]) as file:
    rna = Seq(file.read().strip())

protein = rna.translate(to_stop=True)
print(protein)
