# Rosalind with Biopython

My solutions to [Rosalind](https://rosalind.info/problems/list-view/) bioinformatics problems, written in Python with [Biopython](https://biopython.org/). I am a biotechnology student using this repository to practice sequence analysis.


## Progress

A ticked box means the solution is in this repository.

### Bioinformatics Stronghold

| Done | ID | Problem | Biopython / Python tool |
|---|---|---|---|
| [ ] | [DNA](https://rosalind.info/problems/dna/) | Counting DNA Nucleotides | `Seq.count` |
| [ ] | [RNA](https://rosalind.info/problems/rna/) | Transcribing DNA into RNA | `Seq.transcribe` |
| [ ] | [REVC](https://rosalind.info/problems/revc/) | Complementing a Strand of DNA | `Seq.reverse_complement` |
| [ ] | [GC](https://rosalind.info/problems/gc/) | Computing GC Content | `SeqIO`, `gc_fraction` |
| [ ] | [HAMM](https://rosalind.info/problems/hamm/) | Counting Point Mutations | `zip` |
| [ ] | [PROT](https://rosalind.info/problems/prot/) | Translating RNA into Protein | `Seq.translate` |
| [ ] | [SPLC](https://rosalind.info/problems/splc/) | RNA Splicing | `SeqIO`, `Seq.translate` |
| [ ] | [ORF](https://rosalind.info/problems/orf/) | Open Reading Frames | `Seq.translate`, `reverse_complement` |
| [ ] | [REVP](https://rosalind.info/problems/revp/) | Locating Restriction Sites | `Seq.reverse_complement` |

### Bioinformatics Armory

| Done | ID | Problem | Biopython / Python tool |
|---|---|---|---|
| [ ] | [INI](https://rosalind.info/problems/ini/) | Introduction to the Bioinformatics Armory | `Seq.count` |
| [ ] | [GBK](https://rosalind.info/problems/gbk/) | GenBank Introduction | `Bio.Entrez` |
| [ ] | [FRMT](https://rosalind.info/problems/frmt/) | Data Formats | `Entrez`, `SeqIO` |
| [ ] | [TFSQ](https://rosalind.info/problems/tfsq/) | FASTQ Format Introduction | `SeqIO.convert` |
| [ ] | [PHRE](https://rosalind.info/problems/phre/) | Read Quality Distribution | `SeqIO.parse` (FASTQ) |

## Note

These are learning solutions. If you are solving Rosalind yourself, try each problem before reading the code.
