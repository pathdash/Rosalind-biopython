import sys
from Bio import SeqIO

dna = SeqIO.read(sys.argv[1], "fasta").seq()
