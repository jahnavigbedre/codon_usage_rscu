# 🧬 Codon Usage & RSCU Analysis

This project performs a **comprehensive codon usage analysis** of coding DNA sequences (CDS) and calculates the **Relative Synonymous Codon Usage (RSCU)**.  
It also generates a **visual representation** of codon usage, highlighting which codons are preferred or underrepresented.

This can be useful for:

* Studying **codon bias** in genes
* Optimizing genes for **heterologous expression**
* Comparative genomics and **molecular evolution studies**

---

## 📂 Project Structure

```

codon\_usage\_rscu/
│
├── data/
│   └── lacZ\_cds.fasta.txt       # Input coding sequence in FASTA format
│
├── results/
│   ├── codon\_usage\_rscu.csv     # CSV file containing codon counts + RSCU values
│   └── codon\_usage\_rscu.png     # Bar plot visualizing codon usage
│
├── src/
│   └── codon\_usage\_rscu.py      # Main Python script for analysis
│
└── README.md                    # Project documentation (this file)

````

---

## ⚙️ Installation

1. **Clone the repository**

```bash
git clone https://github.com/your-username/codon_usage_rscu.git
cd codon_usage_rscu
````

2. **Install required Python libraries**

```bash
pip install biopython pandas matplotlib
```

> **Note:** Python 3.7+ is recommended.

---

## ▶️ Usage

Run the analysis script:

```bash
cd src
python codon_usage_rscu.py
```

The script will:

1. Read the coding sequence from `data/lacZ_cds.fasta.txt`
2. Count codon frequencies
3. Compute **RSCU values** for all codons
4. Save results in `results/codon_usage_rscu.csv`
5. Generate a bar plot `results/codon_usage_rscu.png` showing codon usage patterns

---

## 📊 Output

### 1. CSV File (`codon_usage_rscu.csv`)

The CSV contains the following columns:

| Codon | Amino Acid | Count | RSCU |
| ----- | ---------- | ----- | ---- |
| GCT   | A          | 12    | 0.75 |
| GCC   | A          | 24    | 1.50 |
| ...   | ...        | ...   | ...  |

### 2. Bar Plot (`codon_usage_rscu.png`)

* **X-axis:** Codons
* **Y-axis:** RSCU values
* Red dashed line indicates **RSCU = 1.0** (no codon bias)
* Bars above 1 → **preferred codons**
* Bars below 1 → **underrepresented codons**

---

## 🧬 About RSCU

**Relative Synonymous Codon Usage (RSCU)** measures how frequently a codon is used relative to the expectation if all synonymous codons for an amino acid were used equally.

$$
RSCU = \frac{\text{Observed frequency of a codon}}{\text{Expected frequency under equal usage}}
$$

* **RSCU > 1** → Codon is **preferred**
* **RSCU < 1** → Codon is **underrepresented**
* **RSCU = 1** → Codon usage is **neutral / unbiased**

---

## 🚀 Example Run

```bash
$ python codon_usage_rscu.py
Reading input: data/lacZ_cds.fasta.txt
Calculating codon counts...
Calculating RSCU values...
Results saved:
CSV  -> results/codon_usage_rscu.csv
Plot -> results/codon_usage_rscu.png
```

---

## 🔮 Extensions & Ideas

* Highlight **strongly preferred codons** (e.g., RSCU > 1.5) in **red**
* Compare codon usage patterns **across multiple genes or organisms**
* Integrate **Codon Adaptation Index (CAI)** analysis for **gene expression optimization**
* Extend to **multi-gene datasets** for genome-wide codon bias studies
* Generate **interactive plots** with `plotly` or `seaborn`

---

## 📚 References

1. Sharp, P.M., & Li, W\.H. (1987). *The codon Adaptation Index — a measure of directional synonymous codon usage bias, and its potential applications.* Nucleic Acids Research, 15(3), 1281–1295.
2. Ikemura, T. (1981). *Correlation between the abundance of Escherichia coli transfer RNAs and the occurrence of the respective codons in its protein genes.* Journal of Molecular Biology, 146(1), 1–21.
3. Biopython Tutorial & Cookbook: [https://biopython.org/](https://biopython.org/)

---

## 📝 License

This project is licensed under the **MIT License** – feel free to fork, modify, and use it in your research or teaching projects.

---
