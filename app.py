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