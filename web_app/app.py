import streamlit as st
import difflib

st.set_page_config(layout="wide")
st.title("📄 Visual File Comparer")
st.write("Upload two text files to instantly highlight the differences.")

# Create two columns for file uploading
col1, col2 = st.columns(2)

with col1:
    file1 = st.file_uploader("Upload Original File (File A)", type=["txt", "py", "md", "json"])
with col2:
    file2 = st.file_uploader("Upload Modified File (File B)", type=["txt", "py", "md", "json"])

if file1 and file2:
    # Read the contents of the files
    file1_lines = file1.read().decode("utf-8").splitlines()
    file2_lines = file2.read().decode("utf-8").splitlines()

    st.subheader("Comparison Result")

    # Generate the HTML side-by-side diff
    html_diff = difflib.HtmlDiff().make_file(
        file1_lines, 
        file2_lines, 
        fromdesc=file1.name, 
        todesc=file2.name
    )

    # Render the HTML safely inside the Streamlit app
    st.components.v1.html(html_diff, height=600, scrolling=True)
else:
    st.info("Please upload both files to see the comparison.")