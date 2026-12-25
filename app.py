"""
DrugTarget Mapper — Breast Cancer
A small classroom Streamlit prototype.

Run from the folder containing this file:
    python -m pip install streamlit pandas matplotlib
    python -m streamlit run app.py

Optional local data files:
    data/genes.csv
    data/drugs.csv

If the CSV files are not found, the app uses the small illustrative
demo dataset below. Demo values are for programming practice only.
They are not clinical evidence or treatment recommendations.
"""

from pathlib import Path
import math

import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st


st.set_page_config(page_title="DrugTarget Mapper", page_icon="🧬", layout="wide")
st.title("🧬 DrugTarget Mapper")
st.subheader("Breast Cancer Gene–Drug Mapping and Target Ranking")
st.caption("Educational classroom prototype • Local CSV data or labelled demonstration data")

DEMO_GENES = pd.DataFrame([
    {"gene_symbol":"BRCA1","protein_name":"BRCA1 DNA repair associated","association_score":0.91,"disease":"Breast cancer","description":"Involved in DNA damage repair."},
    {"gene_symbol":"BRCA2","protein_name":"BRCA2 DNA repair associated","association_score":0.89,"disease":"Breast cancer","description":"Involved in DNA damage repair."},
    {"gene_symbol":"ESR1","protein_name":"Estrogen receptor 1","association_score":0.87,"disease":"Breast cancer","description":"Encodes estrogen receptor alpha."},
    {"gene_symbol":"ERBB2","protein_name":"Receptor tyrosine kinase erbB-2","association_score":0.90,"disease":"Breast cancer","description":"Encodes the HER2 receptor."},
    {"gene_symbol":"PIK3CA","protein_name":"PI3K catalytic subunit alpha","association_score":0.84,"disease":"Breast cancer","description":"Encodes a component of PI3K signalling."}
])

DEMO_DRUGS = pd.DataFrame([
    {"gene_symbol":"ESR1","drug_name":"Tamoxifen","stage":"Approved","stage_score":1.00,"indication":"Example record; verify indication and context."},
    {"gene_symbol":"ESR1","drug_name":"Fulvestrant","stage":"Approved","stage_score":1.00,"indication":"Example record; verify indication and context."},
    {"gene_symbol":"ERBB2","drug_name":"Trastuzumab","stage":"Approved","stage_score":1.00,"indication":"Example record; verify indication and context."},
    {"gene_symbol":"ERBB2","drug_name":"Lapatinib","stage":"Approved","stage_score":1.00,"indication":"Example record; verify indication and context."},
    {"gene_symbol":"PIK3CA","drug_name":"Alpelisib","stage":"Approved","stage_score":1.00,"indication":"Example record; verify indication and context."}
])

DATA_FOLDER = Path("data")
GENE_FILE = DATA_FOLDER / "genes.csv"
DRUG_FILE = DATA_FOLDER / "drugs.csv"

@st.cache_data
def load_data():
    """Load both local CSV files, or use clearly labelled demo records."""
    if GENE_FILE.exists() and DRUG_FILE.exists():
        return pd.read_csv(GENE_FILE), pd.read_csv(DRUG_FILE), "Local CSV files"
    return DEMO_GENES.copy(), DEMO_DRUGS.copy(), "Built-in illustrative demonstration data"

genes, drugs, data_source = load_data()

required_gene_columns = {"gene_symbol", "protein_name", "association_score"}
required_drug_columns = {"gene_symbol", "drug_name", "stage", "stage_score"}
missing_gene = required_gene_columns - set(genes.columns)
missing_drug = required_drug_columns - set(drugs.columns)

if missing_gene or missing_drug:
    st.error("Your CSV files are missing required columns.")
    if missing_gene:
        st.write("Missing from genes.csv:", sorted(missing_gene))
    if missing_drug:
        st.write("Missing from drugs.csv:", sorted(missing_drug))
    st.stop()

genes = genes.copy()
drugs = drugs.copy()
genes["gene_symbol"] = genes["gene_symbol"].astype(str).str.strip().str.upper()
drugs["gene_symbol"] = drugs["gene_symbol"].astype(str).str.strip().str.upper()
genes["association_score"] = pd.to_numeric(genes["association_score"], errors="coerce").fillna(0).clip(0, 1)
drugs["stage_score"] = pd.to_numeric(drugs["stage_score"], errors="coerce").fillna(0).clip(0, 1)

if "description" not in genes.columns:
    genes["description"] = "No description supplied in the dataset."
if "disease" not in genes.columns:
    genes["disease"] = "Not specified"
if "indication" not in drugs.columns:
    drugs["indication"] = "Not specified in the dataset."

drug_counts = drugs.groupby("gene_symbol").size()
genes["drug_count"] = genes["gene_symbol"].map(drug_counts).fillna(0).astype(int)
maximum_log_count = math.log1p(max(genes["drug_count"].max(), 1))
genes["D"] = genes["drug_count"].apply(lambda count: math.log1p(count) / maximum_log_count if maximum_log_count else 0.0)
highest_stage = drugs.groupby("gene_symbol")["stage_score"].max()
genes["C"] = genes["gene_symbol"].map(highest_stage).fillna(0).astype(float)
genes["A"] = genes["association_score"]
genes["final_score"] = genes["A"] * 0.50 + genes["D"] * 0.30 + genes["C"] * 0.20
ranked_genes = genes.sort_values("final_score", ascending=False).reset_index(drop=True)
ranked_genes.insert(0, "rank", ranked_genes.index + 1)

st.sidebar.title("Project Menu")
page = st.sidebar.radio("Choose a section:", ["Overview", "Gene Search", "Drug Mapping", "Target Ranking", "About"])
st.sidebar.info(f"Data source: {data_source}")

if page == "Overview":
    st.header("Project Overview")
    c1, c2, c3 = st.columns(3)
    c1.metric("Gene Records", len(genes))
    c2.metric("Drug Records", len(drugs))
    c3.metric("Genes with Drug Records", int((genes["drug_count"] > 0).sum()))
    st.markdown("### What does this application do?")
    st.write("DrugTarget Mapper is a beginner-level bioinformatics prototype. It organizes gene and drug records, connects them using a shared gene symbol, and calculates an educational ranking score.")
    st.markdown("### Project workflow")
    st.write("1. Load gene and drug CSV files.\n2. Search for a gene.\n3. Match drug records using gene_symbol.\n4. Calculate the weighted ranking score.\n5. Display tables and a chart.")
    st.markdown("### Gene dataset preview")
    st.dataframe(genes, use_container_width=True)

elif page == "Gene Search":
    st.header("Gene Search")
    search_text = st.text_input("Enter a gene symbol or protein name:", placeholder="For example: BRCA1 or estrogen receptor")
    if search_text:
        result = genes[genes["gene_symbol"].str.contains(search_text, case=False, na=False) | genes["protein_name"].str.contains(search_text, case=False, na=False)]
        if not result.empty:
            st.success(f"{len(result)} matching record(s) found.")
            st.dataframe(result, use_container_width=True)
        else:
            st.warning("No matching gene was found.")
    else:
        st.info("Enter BRCA1, BRCA2, ESR1, ERBB2 or PIK3CA to begin.")
    st.markdown("### Available genes")
    st.write(", ".join(sorted(genes["gene_symbol"].unique())))

elif page == "Drug Mapping":
    st.header("Gene-to-Drug Mapping")
    selected_gene = st.selectbox("Select a gene:", sorted(genes["gene_symbol"].unique()))
    matches = drugs[drugs["gene_symbol"] == selected_gene]
    st.subheader(f"Drug records for {selected_gene}")
    if not matches.empty:
        st.success(f"{len(matches)} matching drug record(s) found.")
        st.dataframe(matches, use_container_width=True)
    else:
        st.warning("No drug records are available for this gene.")
    st.caption("A matching row is a dataset relationship. It does not prove direct drug binding, effectiveness or suitability for a patient.")

elif page == "Target Ranking":
    st.header("Target Ranking")
    st.write("Genes are sorted from the highest to the lowest educational score.")
    cols = ["rank", "gene_symbol", "protein_name", "A", "D", "C", "drug_count", "final_score"]
    st.dataframe(ranked_genes[cols].style.format({"A":"{:.2f}", "D":"{:.2f}", "C":"{:.2f}", "final_score":"{:.3f}"}), use_container_width=True)
    st.markdown("### Ranking chart")
    chart = ranked_genes.sort_values("final_score", ascending=True)
    fig, ax = plt.subplots(figsize=(9, 4))
    ax.barh(chart["gene_symbol"], chart["final_score"], color="#3196AD")
    ax.set_xlabel("Educational ranking score")
    ax.set_ylabel("Gene")
    ax.set_title("Gene Ranking — Breast Cancer Example")
    ax.set_xlim(0, 1)
    fig.tight_layout()
    st.pyplot(fig)
    plt.close(fig)
    st.info("The ranking is an educational heuristic, not a clinically validated model. A higher score does not mean a better treatment.")

elif page == "About":
    st.header("About DrugTarget Mapper")
    st.write("DrugTarget Mapper is an educational Python prototype for exploring prepared breast cancer gene and drug records.")
    st.markdown("### Libraries used")
    st.write("- **Python:** Main programming language.\n- **Pandas:** Reads and processes CSV tables.\n- **Streamlit:** Creates the interactive dashboard.\n- **Matplotlib:** Creates the ranking chart.\n- **math:** Provides the logarithmic function used for normalisation.")
    st.markdown("### Ranking formula")
    st.latex(r"S = (A \\times 0.50) + (D \\times 0.30) + (C \\times 0.20)")
    st.write("- **A:** Disease association score (50%).\n- **D:** Log-normalised drug count (30%).\n- **C:** Highest recorded drug stage score (20%).")
    st.markdown("### Project limitations")
    st.warning("This application uses a small prepared local dataset. It does not retrieve live external data, discover new medicines, diagnose patients, predict treatment response or recommend treatment. The scoring method is an educational heuristic and is not clinically validated.")
    st.markdown("### Project maintainer")
    st.write("**Kashif Ali**")
    st.caption("Individual portfolio adaptation of a classroom group project.")

st.divider()
st.caption("DrugTarget Mapper • Educational prototype only • Not for diagnosis or treatment decisions")
