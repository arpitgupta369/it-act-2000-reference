# it-act-2000-reference

**A searchable, plain-language reference to key sections of the IT Act, 2000 and IT Rules, 2021 — static site plus a Python CLI over the same JSON dataset.**

> **Disclaimer:** Educational reference and workflow demonstration only — **NOT legal advice, and not affiliated with any government body.** These are simplified summaries, not the authoritative statutory text.

## Why this project

My MeitY traineeship in the **Cyber Law & Data Governance Division** and my **MCLIS (Master of Cyber Law & Information Security, NLIU Bhopal)** studies revolved around the IT Act, 2000 and the IT (Intermediary Guidelines & Digital Media Ethics Code) Rules, 2021. Analysts, GRC teams and citizens constantly need to answer "which section covers this and what's the penalty?" without wading through the bare Act. This project turns the sections I worked with most into a fast, offline, client-side reference — the same curated JSON drives both a zero-backend website and a command-line search tool.

## Features

- **Curated JSON dataset** of 14 key sections — 43, 43A, 65, 66, 66C, 66D, 66E, 66F, 67, 69, 69A, 70, 70B, 79 — plus 6 IT Rules 2021 highlights, each with a plain-language summary and the penalty/consequence.
- **Static site** (`index.html`) with live client-side **search and category filtering** in vanilla JS — no backend, no build step.
- Works from `file://` too: the dataset is also bundled as `data.js`, so the page runs without a server.
- **Python CLI** (`search.py`) over the same JSON: exact section lookup, free-text search, list, and JSON output.
- **`--demo`** in the CLI runs a scripted tour (looks up 69A, searches phishing/takedown/CERT-In).
- Pure **standard library** for the CLI; no dependencies anywhere.

## Tech stack

- Static site: HTML + CSS + vanilla JavaScript (no framework, no backend).
- CLI: Python 3 (standard library only: `argparse`, `json`).

## Installation

```bash
git clone https://github.com/arpitgupta369/it-act-2000-reference.git
cd it-act-2000-reference
python --version   # Python 3.8+  (only needed for the CLI)
```

## Usage

### Website

Open `index.html` directly in a browser, or serve the folder:

```bash
python -m http.server 8000
# then browse to http://127.0.0.1:8000
```

Type in the search box (e.g. `phishing`, `69A`, `takedown`, `intermediary`) or click a category chip to filter.

### CLI

```bash
python search.py --demo                 # scripted demonstration
python search.py --section 69A          # exact lookup
python search.py --query phishing       # free-text search
python search.py --list                 # list every entry
python search.py --section 66D --json   # machine-readable output
```

Expected output:

```
$ python search.py --section 66D
========================================================================
Section 66D -- Cheating by personation using computer resource
Category: Criminal
Nature:   Cognizable, bailable
------------------------------------------------------------------------
Cheating by personation (pretending to be someone else) by means of any
communication device or computer resource — the legal basis for many
phishing, vishing and online-fraud cases.

Penalty:  Imprisonment up to 3 years and fine up to Rs. 1 lakh.
Keywords: cheating, personation, phishing, impersonation, fraud, vishing
```

## Project structure

```
it-act-2000-reference/
├── index.html             # static reference site
├── styles.css             # site styling (dark theme)
├── app.js                 # client-side search/filter (vanilla JS)
├── data.js                # dataset wrapped for file:// use (auto-generated)
├── search.py              # Python CLI over the dataset
├── data/
│   └── it_act_sections.json   # the source-of-truth dataset
├── README.md
├── LICENSE
└── .gitignore
```

`data.js` is generated from `data/it_act_sections.json`; regenerate it after editing the dataset:

```bash
python -c "import json;d=json.load(open('data/it_act_sections.json',encoding='utf-8'));open('data.js','w',encoding='utf-8').write('window.IT_ACT_DATA = '+json.dumps(d,ensure_ascii=False,indent=2)+';')"
```

## Disclaimer

For **educational reference only**. This is **not legal advice**, is **not affiliated with any government body**, and the summaries are simplified and may omit amendments, provisos and case law. Always consult the official IT Act, 2000 (as amended by the IT (Amendment) Act, 2008), the IT Rules, 2021, and qualified counsel for any real matter.

---

Built by **Arpit Gupta** — [LinkedIn](https://linkedin.com/in/arpit-gupta-060b302a7/) · [GitHub](https://github.com/arpitgupta369)
