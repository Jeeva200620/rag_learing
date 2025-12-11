import streamlit as st
from query_data import query_rag

st.set_page_config(page_title="RAG Tutorial", page_icon="🪄")

st.title("🪄 RAG Tutorial")
st.markdown("Ask a question about the provided documents!")

# Input field
query_text = st.text_input("Enter your query:", placeholder="Who is the headmaster of Hogwarts?")

# Button to submit
if st.button("Submit", type="primary"):
    if query_text:
        with st.spinner("Searching and generating answer..."):
            try:
                response_text, sources = query_rag(query_text)
                
                st.markdown("### Response")
                st.write(response_text)
                
                with st.expander("View Sources"):
                    st.write(sources)
            except Exception as e:
                st.error(f"An error occurred: {e}")
    else:
        st.warning("Please enter a query.")
