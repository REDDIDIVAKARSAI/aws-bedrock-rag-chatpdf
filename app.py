import os
import boto3
import streamlit as st

from langchain_community.embeddings import BedrockEmbeddings
from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS

# Bedrock client
bedrock_runtime = boto3.client(
    service_name="bedrock-runtime",
    region_name="us-east-1"
)

bedrock_embeddings = BedrockEmbeddings(
    model_id="amazon.titan-embed-text-v1",
    client=bedrock_runtime
)

# ---------------- DATA INGESTION ----------------
def data_ingestion():
    loader = PyPDFDirectoryLoader("data")
    documents = loader.load()

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    docs = text_splitter.split_documents(documents)
    return docs

# ---------------- VECTOR STORE ----------------
def get_vector_store(docs):
    vectorstore = FAISS.from_documents(docs, bedrock_embeddings)
    vectorstore.save_local("faiss_index")

# ---------------- NOVA RESPONSE ----------------
def get_response_llm(vectorstore, query):

    # Step 1: retrieve docs
    docs = vectorstore.similarity_search(query, k=3)

    # Step 2: combine context
    context = "\n\n".join([doc.page_content for doc in docs])

    # Step 3: prepare messages (IMPORTANT FIX)
    messages = [
        {
            "role": "user",
            "content": [
                {
                    "text": f"""
You are a precise QA assistant.

Answer ONLY from the provided context.
If the answer is not present, say "I don't know".
Do not add external knowledge.

<context>
{context}
</context>

Question:
{query}

Provide a clear answer in 150-200 words.
"""
                }
            ]
        }
    ]

    # Step 4: call Bedrock (CORRECT API)
    response = bedrock_runtime.converse(
        modelId="amazon.nova-lite-v1:0",
        messages=messages,
        inferenceConfig={
            "maxTokens": 512,
            "temperature": 0.7,
            "topP": 0.9
        }
    )

    # Step 5: extract output
    return response["output"]["message"]["content"][0]["text"]

# ---------------- STREAMLIT ----------------
def main():
    st.set_page_config(page_title="Chat PDF (Bedrock RAG)")
    st.header("Chat with PDF using AWS Bedrock 💁")

    user_question = st.text_input("Ask a question from your PDFs")

    with st.sidebar:
        st.title("Vector Store Management")

        if st.button("Update Vectors"):
            with st.spinner("Processing documents..."):
                docs = data_ingestion()
                get_vector_store(docs)
                st.success("Vector store created successfully!")

    if st.button("Get Answer") and user_question:
        with st.spinner("Generating response..."):
            vectorstore = FAISS.load_local(
                "faiss_index",
                bedrock_embeddings,
                allow_dangerous_deserialization=True
            )

            answer = get_response_llm(vectorstore, user_question)

            st.write(answer)
            st.success("Done")

if __name__ == "__main__":
    main()