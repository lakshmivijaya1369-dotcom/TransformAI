
import streamlit as st


def show_header(title, description):

    st.markdown(
        f"""
        <div class="main-header">
            <p class="small-heading">TRANSFORMAI WORKSPACE</p>
            <h1>{title}</h1>
            <p class="subtitle">{description}</p>
        </div>
        """,
        unsafe_allow_html=True
    )
