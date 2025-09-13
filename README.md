Perfect 👍 You want a **GitHub-ready `README.md`** that looks clean, professional, and explains everything for someone who lands on your repo.
Here’s a polished version formatted for GitHub:

---

```markdown
# 🧬 Codon Usage & RSCU Analysis

This project analyzes **codon usage bias** in a coding DNA sequence and calculates the **Relative Synonymous Codon Usage (RSCU)** values.  
It also generates a **bar plot** showing codon usage patterns, highlighting deviations from equal codon usage.

---

## 📂 Project Structure

```

codon\_usage\_rscu/
│
├── data/
│   └── lacZ\_cds.fasta.txt      # Input FASTA file (coding sequence)
│
├── results/
│   ├── codon\_usage\_rscu.csv    # Output CSV (codon counts + RSCU)
│   └── codon\_usage\_rscu.png    # Bar plot of codon usage
│
└── src/
└── codon\_usage\_rscu.py     # Main analysis script

````

---

## ⚙️ Installation

Clone this repository and install required Python libraries:

```bash
git clone https://github.com/your-username/codon_usage_rscu.git
cd codon_usage_rscu
pip install biopython pandas matplotlib
````

---

## ▶️ Usage

Run the script from the `src/` folder:

```bash
cd src
python codon_usage_rscu.py
```

The script will:

* Read the coding sequence from `data/lacZ_cds.fasta.txt`
* Count codon frequencies
* Compute **RSCU values**
* Save results to `results/codon_usage_rscu.csv`
* Generate a bar plot in `results/codon_usage_rscu.png`

---

## 📊 Output

### 1. CSV (`codon_usage_rscu.csv`)

| Codon | Amino Acid | Count | RSCU |
| ----- | ---------- | ----- | ---- |
| GCT   | A          | 12    | 0.75 |
| GCC   | A          | 24    | 1.50 |
| ...   | ...        | ...   | ...  |

### 2. Plot (`codon_usage_rscu.png`)

* X-axis: Codons
* Y-axis: RSCU values
* Red dashed line at **RSCU = 1.0** (equal usage expectation)
* Bars above 1 → **preferred codons**
* Bars below 1 → **underrepresented codons**

---

## 🧬 What is RSCU?

Relative Synonymous Codon Usage (RSCU) measures codon bias.

$$
RSCU = \frac{\text{observed frequency of a codon}}{\text{expected frequency under equal usage}}
$$

* **RSCU > 1** → Codon used more than expected
* **RSCU < 1** → Codon used less than expected
* **RSCU = 1** → No bias

---

## 🚀 Example Run

```bash
Results saved to:
CSV  -> results/codon_usage_rscu.csv
Plot -> results/codon_usage_rscu.png
```

---

## 🔮 Extensions

* Highlight codons with **RSCU > 1.5** in red (strongly preferred codons)
* Compare codon usage across **multiple genes**
* Perform **Codon Adaptation Index (CAI)** analysis for expression optimization

---

## 📝 License

This project is released under the MIT License.
Feel free to fork, modify, and use it in your research or projects.

---

✨ Developed as a **quick one-day bioinformatics project**.

```

---

👉 If you push this repo to GitHub with that `README.md`, it will look neat with headings, tables, code blocks, and math.  

Do you also want me to **add example screenshots (CSV + plot preview)** in the README so your GitHub page looks even better?
```
