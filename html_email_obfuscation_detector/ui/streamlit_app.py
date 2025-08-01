import streamlit as st
from detector.obfuscation_detector import analyze_html_file
from report.report_generator import generate_report
import os

st.title("📧 HTML Email Obfuscation Detector")

# File uploader
uploaded_file = st.file_uploader("Upload an HTML email file", type=["html"])

if uploaded_file:
    # Save the uploaded file temporarily
    temp_file_path = "temp_uploaded_file.html"
    with open(temp_file_path, "wb") as f:
        f.write(uploaded_file.read())

    # Analyze the file
    results = analyze_html_file(temp_file_path)

    # Show results
    st.subheader("🔍 Suspicious Elements Found:")
    if results:
        for item in results:
            st.json(item)
        generate_report(results, output_file="report.json")
        st.success("✅ Report saved to report.json")
    else:
        st.info("✅ No suspicious elements found.")

    # Delete temp file (optional cleanup)
    os.remove(temp_file_path)
