import streamlit as st
from generator import generate_policies
from utils import generate_txt, generate_docx, generate_pdf

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="ISO 27001 AI Policy Generator",
    page_icon="🔒",
    layout="wide"
)

# -----------------------------
# Header
# -----------------------------
st.title("🔒 ISO 27001 AI Policy Generator")
st.markdown(
    "Generate enterprise-grade ISO 27001:2022 security policies using Google Gemini AI."
)

# -----------------------------
# Sidebar
# -----------------------------
st.sidebar.title("⚙️ Configuration")

company = st.sidebar.selectbox(
    "Company Type",
    [
        "Bank",
        "FinTech",
        "Startup",
        "Healthcare",
        "IT Company"
    ]
)

jurisdiction = st.sidebar.selectbox(
    "Jurisdiction",
    [
        "RBI",
        "GDPR",
        "CCPA",
        "ISO Global"
    ]
)

scope = st.sidebar.multiselect(
    "Select Scope",
    [
        "Cloud Infrastructure",
        "Network Security",
        "Application Security",
        "HR & Employee Data"
    ]
)

generate = st.sidebar.button("🚀 Generate Policies")

# -----------------------------
# Generate
# -----------------------------
if generate:

    if len(scope) == 0:
        st.error("Please select at least one scope.")
        st.stop()

    with st.spinner("🤖 Generating ISO 27001 Policies..."):

        result = generate_policies(
            company,
            scope,
            jurisdiction
        )

    st.success("✅ Policies Generated Successfully")

    risk = result["risk_score"]

    # -----------------------------
    # Risk Dashboard
    # -----------------------------
    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Risk Score", risk["score"])
    col2.metric("Risk Level", risk["level"])
    col3.metric("Coverage", risk["coverage"])
    col4.metric("Recommendation", risk["recommendation"])

    st.divider()

    # -----------------------------
    # Tabs
    # -----------------------------
    tab1, tab2, tab3 = st.tabs(
        [
            "📘 Information Security",
            "🔑 Access Control",
            "🛡 Data Protection"
        ]
    )

    with tab1:
        st.markdown(result["policies"][0])

    with tab2:
        st.markdown(result["policies"][1])

    with tab3:
        st.markdown(result["policies"][2])

    st.divider()

    # -----------------------------
    # Downloads
    # -----------------------------
    txt = generate_txt(result["policies"])
    docx = generate_docx(result["policies"])
    pdf = generate_pdf(result["policies"])

    d1, d2, d3 = st.columns(3)

    with d1:
        st.download_button(
            label="📄 Download TXT",
            data=txt,
            file_name="ISO27001_Policies.txt",
            mime="text/plain"
        )

    with d2:
        st.download_button(
            label="📝 Download DOCX",
            data=docx,
            file_name="ISO27001_Policies.docx",
            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
        )

    with d3:
        st.download_button(
            label="📕 Download PDF",
            data=pdf,
            file_name="ISO27001_Policies.pdf",
            mime="application/pdf"
        )