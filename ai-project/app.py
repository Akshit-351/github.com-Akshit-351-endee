import streamlit as st
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import CharacterTextSplitter

# Title
st.title("📄 AI PDF Chatbot (Simple Version)")
st.write("Upload a PDF and ask questions")

# Upload PDF
uploaded_file = st.file_uploader("Upload a PDF", type="pdf")

if uploaded_file:
    # Save PDF temporarily
    with open("temp.pdf", "wb") as f:
        f.write(uploaded_file.read())

    # Load PDF
    loader = PyPDFLoader("temp.pdf")
    documents = loader.load()

    # Split text into chunks
    text_splitter = CharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    texts = text_splitter.split_documents(documents)

    # Input query
    query = st.text_input("Ask a question")

    if query:
        best_match = ""
        max_score = 0

        # Smarter matching logic
        for text in texts:
            content = text.page_content.lower()
            score = sum(word in content for word in query.lower().split())

            if score > max_score:
                max_score = score
                best_match = text.page_content

        # Show result
        if best_match:
            st.write("### Answer:")
            st.write(best_match)
        else:
            st.write("No relevant answer found. Try different question.")