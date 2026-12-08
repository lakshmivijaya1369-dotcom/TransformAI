
import streamlit as st


def show_result(result, output_type):

    st.markdown(f"## Generated {output_type}")

    if not result:
        st.warning("No result available.")
        return

    st.markdown(result)

    st.download_button(
        "Download Result",
        data=result,
        file_name="TransformAI_Result.txt",
        mime="text/plain"
    )
