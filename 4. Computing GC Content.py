import sys
from Bio import SeqIO
from Bio.SeqUtils import gc_fraction

records = SeqIO.parse(sys.argv[1], "fasta")

best_record = max(records, key=lambda rec: gc_fraction(rec.seq))
highest_gc = gc_fraction(best_record.seq) * 100

print(best_record.id)
print(f"{highest_gc:.6f}")
