DRUGTARGET MAPPER — BREAST CANCER
=================================

Individual portfolio version
Project maintainer: Kashif Ali

This is an individual portfolio adaptation of a classroom group project.
It is maintained and presented here by Kashif Ali. This wording does not
claim that the original classroom work was completed by one person alone.

PROJECT OVERVIEW
A small educational Python/Streamlit prototype for exploring prepared
breast cancer gene records, matching drug records by gene symbol, and
displaying an illustrative weighted ranking.

PROJECT STRUCTURE
DrugTargetMapper_Kashif_Ali_Portfolio/
|-- app.py
|-- requirements.txt
|-- README.txt
`-- data/
    |-- genes.csv
    `-- drugs.csv

RUN IN VISUAL STUDIO CODE (WINDOWS)
1. Extract/download the project.
2. Open the project folder in VS Code.
3. Select Terminal > New Terminal.
4. Create a virtual environment:
   python -m venv .venv
5. Install packages:
   .\.venv\Scripts\python.exe -m pip install -r requirements.txt
6. Run:
   .\.venv\Scripts\python.exe -m streamlit run app.py
7. Open the local URL printed in the terminal (normally
   http://localhost:8501). Keep the terminal open.

MAIN FEATURES
- Overview of supplied gene and drug records
- Gene search by symbol or protein name
- Gene-to-drug record mapping using gene_symbol
- Weighted target ranking and a bar chart
- About section describing tools, formula and limitations

RANKING FORMULA
Final Score = (A x 0.50) + (D x 0.30) + (C x 0.20)
A = Disease association score
D = Log-normalised drug count
C = Highest recorded drug stage score

SCIENTIFIC AND EDUCATIONAL LIMITATIONS
This is a classroom prototype, not a clinical tool. The supplied dataset
is small and intended for demonstrating the software workflow. Numerical
association and stage scores are illustrative inputs, not verified
research findings. Drug records and indications must be independently
checked against authoritative sources.

The application does not retrieve live data from external databases,
discover new medicines, prove direct molecular binding, diagnose
patients, predict treatment response, or recommend treatment. The
ranking formula is an educational heuristic and is not clinically
validated. A higher score does not mean a better treatment.
