import streamlit as st
import tempfile
import os
from source.document_loader import load_document
from source.text_splitter import split_documents
from source.vector_store import create_vector_store
from source.retriever import get_relevant_documents
from source.rag_pipeline import generate_answer


# Page Configuration
st.set_page_config(
    page_title="RAG Chatbot",
    page_icon="📚",
    layout="centered"
)

# Application Title
st.title("📚 Document AI Assistant")
st.caption("Upload your documents and ask questions based on their content.")

# Initialize Session State
if "vector_store" not in st.session_state:
    st.session_state.vector_store = None

if "messages" not in st.session_state:
    st.session_state.messages = []


# Document Upload Section
st.subheader("Upload Your Document")

uploaded_file = st.file_uploader(
    "Choose a PDF or TXT file",
    type=["pdf", "txt"]
)


# Process Uploaded Document
if uploaded_file is not None:

    if st.button("Process Document"):

        temp_file_path = None

        try:
            with tempfile.NamedTemporaryFile(
                delete=False,
                suffix=os.path.splitext(uploaded_file.name)[1].lower()
            ) as temp_file:

                temp_file.write(uploaded_file.getvalue())
                temp_file_path = temp_file.name

            with st.spinner("Processing your document..."):

                documents = load_document(temp_file_path)

                chunks = split_documents(documents)

                vector_store = create_vector_store(chunks)

                st.session_state.vector_store = vector_store
                st.session_state.messages = []

            st.success("Document processed successfully!")

        except Exception as e:
            st.error(f"Error processing document: {e}")

        finally:
            if temp_file_path and os.path.exists(temp_file_path):
                os.remove(temp_file_path)


# Chatbot Section
st.divider()
st.subheader("Chat with Your Document")


# Display Chat History
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.write(message["content"])


# User Input
if st.session_state.vector_store is None:

    st.info("Please upload and process a document before asking questions.")

else:

    question = st.chat_input("Ask something about your document...")

    if question:

        # Display User Question
        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.write(question)

        # Generate AI Response
        with st.chat_message("assistant"):

            with st.spinner("Finding relevant information..."):

                relevant_documents = get_relevant_documents(
                    st.session_state.vector_store,
                    question
                )

                response = generate_answer(
                    question,
                    relevant_documents
                )

                st.write(response)

        # Save Assistant Response
        st.session_state.messages.append({
            "role": "assistant",
            "content": response
        })
