
import streamlit as st


def show_sidebar():

    with st.sidebar:

        st.markdown("# ✨ TransformAI")

        st.caption("AI Content Transformation Platform")

        st.markdown("---")

        st.markdown("### Navigation")

        page = st.radio(
            "Choose Page",
            [
                "Dashboard",
                "Transform Content",
                "My Documents",
                "About Project"
            ],
            label_visibility="collapsed"
        )

        st.markdown("---")

        st.markdown("### System Status")

        st.success("Frontend Online")

        st.caption("CDS208 Final Project")

    return page
