import streamlit as st
import pandas as pd
import plotly.express as px
import io
import csv

from modules.validation import (
    clean_sequence,
    validate_sequence
)

from modules.sequence_analysis import (
    calculate_gc_content,
    calculate_at_content,
    nucleotide_frequency,
    sequence_length
)

from modules.reverse_complement import reverse_complement

from modules.orf_detection import find_all_orfs


# -------------------------------
# PAGE CONFIGURATION
# -------------------------------

st.set_page_config(
    page_title="DNA Sequence Analyzer",
    page_icon="🧬",
    layout="wide"
)

# ---------------------------------
# CUSTOM APPLICATION THEME
# ---------------------------------

st.markdown("""
<style>

/* Main background */
.stApp {
    background:
        radial-gradient(
            circle at 10% 10%,
            rgba(0, 190, 180, 0.13),
            transparent 35%
        ),
        radial-gradient(
            circle at 90% 80%,
            rgba(0, 130, 220, 0.12),
            transparent 35%
        ),
        linear-gradient(
            135deg,
            #071827 0%,
            #0B2538 50%,
            #102E43 100%
        );
    color: #EAF6FF;
}

/* Main content spacing */
.block-container {
    padding-top: 3rem;
    padding-bottom: 3rem;
}

/* Header */
h1 {
    color: #F0FAFF !important;
    font-weight: 800 !important;
    letter-spacing: -1px;
}

h2, h3 {
    color: #62E6D5 !important;
    font-weight: 700 !important;
}

/* Normal text */
p, label, span {
    color: #D5E7F2;
}

/* Text input areas */
.stTextArea textarea {
    background-color: #102F45 !important;
    color: #FFFFFF !important;
    border: 1px solid #276078 !important;
    border-radius: 12px !important;
}

.stTextArea textarea:focus {
    border: 1px solid #36D6C3 !important;
    box-shadow: 0 0 8px rgba(54, 214, 195, 0.25);
}

/* Buttons */
.stButton button {
    background: linear-gradient(
        90deg,
        #00AFA5,
        #087FCE
    ) !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    font-weight: 700 !important;
    transition: 0.3s ease;
}

.stButton button:hover {
    background: linear-gradient(
        90deg,
        #00C9B8,
        #149BEE
    ) !important;
    box-shadow: 0 0 18px rgba(0, 201, 184, 0.3);
    transform: translateY(-2px);
}

/* Metric cards */
div[data-testid="stMetric"] {
    background: rgba(18, 54, 75, 0.75);
    border: 1px solid #24546A;
    padding: 20px;
    border-radius: 14px;
}

/* Metric values */
div[data-testid="stMetricValue"] {
    color: #53E5D0 !important;
    font-weight: 800;
}

/* Horizontal divider */
hr {
    border-color: #28536A !important;
}

/* File uploader */
div[data-testid="stFileUploader"] {
    background: rgba(17, 53, 73, 0.7);
    border: 1px dashed #38BDB7;
    border-radius: 12px;
    padding: 15px;
}

/* Dataframes */
div[data-testid="stDataFrame"] {
    border: 1px solid #28566C;
    border-radius: 12px;
    overflow: hidden;
}

/* Radio buttons */
.stRadio label {
    color: #DDF7F5 !important;
}

/* Top toolbar */
header[data-testid="stHeader"] {
    background: transparent;
}

/* Download buttons */
.stDownloadButton button {
    background: #123D52 !important;
    color: #67E7D5 !important;
    border: 1px solid #299E9C !important;
    border-radius: 9px !important;
}

</style>
""", unsafe_allow_html=True)


# -------------------------------
# APPLICATION HEADER
# -------------------------------

st.title("DNA Sequence Analysis Tool")

st.markdown(
    """
    Analyze DNA sequences using computational
    bioinformatics algorithms.

    Upload a FASTA file or enter a DNA sequence manually.
    """
)

st.divider()


# -------------------------------
# DNA INPUT
# -------------------------------

st.header("1. Input DNA Sequence")

input_method = st.radio(
    "Choose input method:",
    ["Manual Input", "Upload FASTA File"],
    horizontal=True
)

sequence = ""

if input_method == "Manual Input":

    sequence = st.text_area(
        "Enter DNA sequence:",
        placeholder="ATGGCTAGCTAGGCTAACGT...",
        height=150
    )

else:

    uploaded_file = st.file_uploader(
        "Upload a FASTA file",
        type=["fasta", "fa", "fna", "txt"]
    )

    if uploaded_file is not None:

        content = uploaded_file.getvalue().decode("utf-8")

        # Remove FASTA header lines.
        sequence_lines = [
            line.strip()
            for line in content.splitlines()
            if line.strip() and not line.startswith(">")
        ]

        sequence = "".join(sequence_lines)


# -------------------------------
# ANALYSIS BUTTON
# -------------------------------

analyze = st.button(
    "Analyze DNA Sequence",
    type="primary",
    use_container_width=True
)


if analyze:

    sequence = clean_sequence(sequence)

    # -------------------------------
    # VALIDATION
    # -------------------------------

    is_valid, message = validate_sequence(sequence)

    if not is_valid:

        st.error(message)

    else:

        st.success(message)

        st.divider()

        # -------------------------------
        # BASIC STATISTICS
        # -------------------------------

        st.header("2. Sequence Statistics")

        length = sequence_length(sequence)

        gc = calculate_gc_content(sequence)

        at = calculate_at_content(sequence)

        col1, col2, col3 = st.columns(3)

        col1.metric("Sequence Length", length)

        col2.metric("GC Content", f"{gc}%")

        col3.metric("AT Content", f"{at}%")

        st.divider()

        # -------------------------------
        # NUCLEOTIDE FREQUENCY
        # -------------------------------

        st.header("3. Nucleotide Frequency")

        frequency = nucleotide_frequency(sequence)

        frequency_df = pd.DataFrame(
            list(frequency.items()),
            columns=["Nucleotide", "Count"]
        )

        fig = px.bar(
            frequency_df,
            x="Nucleotide",
            y="Count",
            title="DNA Nucleotide Distribution",
            text="Count"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.dataframe(
            frequency_df,
            use_container_width=True,
            hide_index=True
        )

        st.divider()

        # -------------------------------
        # REVERSE COMPLEMENT
        # -------------------------------

        st.header("4. Reverse Complement Analysis")

        reverse_seq = reverse_complement(sequence)

        st.text_area(
            "Original DNA Sequence",
            sequence,
            height=100
        )

        st.text_area(
            "Reverse Complement Sequence",
            reverse_seq,
            height=100
        )

        st.download_button(
            "Download Reverse Complement",
            reverse_seq,
            file_name="reverse_complement.txt"
        )

        st.divider()

        # -------------------------------
        # ORF DETECTION
        # -------------------------------

        st.header("5. Open Reading Frame Detection")

        orfs = find_all_orfs(sequence)

        if orfs:

            st.success(
                f"{len(orfs)} potential ORF(s) identified."
            )

            orf_df = pd.DataFrame(orfs)

            st.dataframe(
                orf_df[
                    [
                        "strand",
                        "frame",
                        "start",
                        "end",
                        "length",
                        "sequence",
                        "protein"
                    ]
                ],
                use_container_width=True,
                hide_index=True
            )

            # -------------------------------
            # ORF CSV DOWNLOAD
            # -------------------------------

            csv_data = orf_df.to_csv(index=False)

            st.download_button(
                "Download ORF Results",
                csv_data,
                file_name="orf_results.csv",
                mime="text/csv"
            )

        else:

            st.warning(
                "No potential ORFs found in this sequence."
            )

        st.divider()

        # -------------------------------
        # DOWNLOAD REPORT
        # -------------------------------

        st.header("6. Download Analysis Report")

        report = f"""
DNA SEQUENCE ANALYSIS REPORT

Sequence Length: {length}

GC Content: {gc}%

AT Content: {at}%

Nucleotide Frequency:
A: {frequency['A']}
T: {frequency['T']}
G: {frequency['G']}
C: {frequency['C']}

Original Sequence:
{sequence}

Reverse Complement:
{reverse_seq}

Potential ORFs Identified:
{len(orfs)}

"""

        st.download_button(
            "Download Full Analysis Report",
            report,
            file_name="DNA_analysis_report.txt",
            mime="text/plain"
        )

        st.success(
            "DNA sequence analysis completed successfully!"
        )