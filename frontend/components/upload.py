
import streamlit as st


def show_upload():

    uploaded_file = st.file_uploader(
        "Upload your document",
        type=["pdf", "txt"]
    )

    output_type = st.selectbox(
        "Choose output format",
        ["Summary", "Quiz", "Report", "Study Q&A"]
    )

    if uploaded_file:
        st.success(f"Uploaded: {uploaded_file.name}")

    generate = st.button(
        "✨ Transform with AI",
        disabled=uploaded_file is None,
        use_container_width=True
    )

    return uploaded_file, output_type, generate
