from Bio import SeqIO
import pandas as pd
import matplotlib.pyplot as plt
import os

# ====== PATHS ======
input_fasta = r"E:\Projects\codon_usage_rscu\data\lacZ_cds.fasta.txt"
output_csv = r"E:\Projects\codon_usage_rscu\results\codon_usage_rscu.csv"
output_plot = r"E:\Projects\codon_usage_rscu\results\codon_usage_rscu.png"

# ====== GENETIC CODE ======
codon_table = {
    'TTT':'F','TTC':'F','TTA':'L','TTG':'L',
    'CTT':'L','CTC':'L','CTA':'L','CTG':'L',
    'ATT':'I','ATC':'I','ATA':'I','ATG':'M',
    'GTT':'V','GTC':'V','GTA':'V','GTG':'V',
    'TCT':'S','TCC':'S','TCA':'S','TCG':'S',
    'CCT':'P','CCC':'P','CCA':'P','CCG':'P',
    'ACT':'T','ACC':'T','ACA':'T','ACG':'T',
    'GCT':'A','GCC':'A','GCA':'A','GCG':'A',
    'TAT':'Y','TAC':'Y','TAA':'*','TAG':'*',
    'CAT':'H','CAC':'H','CAA':'Q','CAG':'Q',
    'AAT':'N','AAC':'N','AAA':'K','AAG':'K',
    'GAT':'D','GAC':'D','GAA':'E','GAG':'E',
    'TGT':'C','TGC':'C','TGA':'*','TGG':'W',
    'CGT':'R','CGC':'R','CGA':'R','CGG':'R',
    'AGT':'S','AGC':'S','AGA':'R','AGG':'R',
    'GGT':'G','GGC':'G','GGA':'G','GGG':'G'
}

# ====== READ SEQUENCE ======
record = next(SeqIO.parse(input_fasta, "fasta"))
sequence = str(record.seq).upper()

# ====== COUNT CODONS (Skip stop codons) ======
codon_counts = {}
for i in range(0, len(sequence)-2, 3):
    codon = sequence[i:i+3]
    if codon in codon_table and codon_table[codon] != "*":  # skip stop codons
        codon_counts[codon] = codon_counts.get(codon, 0) + 1

# ====== GROUP BY AMINO ACID ======
aa_to_codons = {}
for codon, aa in codon_table.items():
    if aa != "*":  # skip stop codons
        aa_to_codons.setdefault(aa, []).append(codon)

# ====== CALCULATE RSCU ======
rscu_values = {}
for aa, codons in aa_to_codons.items():
    total = sum(codon_counts.get(c, 0) for c in codons)
    if total > 0:
        expected = total / len(codons)
        for codon in codons:
            rscu_values[codon] = codon_counts.get(codon, 0) / expected
    else:
        for codon in codons:
            rscu_values[codon] = 0

# ====== SAVE RESULTS ======
df = pd.DataFrame({
    "Codon": list(codon_counts.keys()),
    "Amino Acid": [codon_table[c] for c in codon_counts.keys()],
    "Count": [codon_counts[c] for c in codon_counts.keys()],
    "RSCU": [rscu_values[c] for c in codon_counts.keys()]
}).sort_values("Amino Acid")

os.makedirs(os.path.dirname(output_csv), exist_ok=True)
df.to_csv(output_csv, index=False)

# ====== PLOT ======
plt.figure(figsize=(12,6))
plt.bar(df["Codon"], df["RSCU"], color="skyblue", edgecolor="black")
plt.axhline(1.0, color="red", linestyle="--")
plt.xticks(rotation=90)
plt.xlabel("Codon")
plt.ylabel("RSCU Value")
plt.title("Codon Usage & RSCU for " + record.id)
plt.tight_layout()
plt.savefig(output_plot, dpi=300)
plt.show()

print(f"✅ Results saved to:\nCSV  -> {output_csv}\nPlot -> {output_plot}")
