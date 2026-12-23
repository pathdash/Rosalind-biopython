from Bio.Seq import Seq

seq = Seq("AGCTTTTCATTCTGACTGCAACGGGCAATATGTCTCTGTGTGGATTAAAAAAAGAGTGTCTGATAGCAGC")
counts = [seq.count(base) for base in "ACGT"]

print(*counts)
