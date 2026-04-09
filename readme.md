# 📄 AWS Bedrock RAG Chat with PDF

A Retrieval-Augmented Generation (RAG) application that allows users to query PDF documents using **AWS Bedrock (Nova Lite)**, **Titan Embeddings**, and a **FAISS vector database**, with an interactive **Streamlit UI**.

---

## 🚀 Features

* 📂 Load and process PDF documents
* ✂️ Intelligent text chunking
* 🧠 Generate embeddings using **Amazon Titan**
* 📊 Store and retrieve vectors using **FAISS**
* 🤖 Answer queries using **Amazon Nova Lite (Bedrock)**
* 💬 Interactive UI built with Streamlit

---

## 🏗️ Architecture

```
PDF Documents
      ↓
Text Chunking
      ↓
Titan Embeddings (AWS)
      ↓
FAISS Vector Store
      ↓
Similarity Search (Top-K)
      ↓
Context + Query
      ↓
Nova Lite (LLM)
      ↓
Final Answer
```

---

## 🧰 Tech Stack

* **AWS Bedrock**

  * Nova Lite (LLM)
  * Titan Embeddings
* **LangChain**
* **FAISS**
* **Streamlit**
* **Python**

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/aws-bedrock-rag-chatpdf.git
cd aws-bedrock-rag-chatpdf
```

---

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 3️⃣ Configure AWS

```bash
aws configure
```

Provide:

* AWS Access Key
* AWS Secret Key
* Region: `us-east-1`

---

### 4️⃣ Enable Models in Bedrock

Go to AWS Console → **Amazon Bedrock → Model Access**

Enable:

* `amazon.nova-lite-v1:0`
* `amazon.titan-embed-text-v1`

---

### 5️⃣ Add PDF Files

Place your PDFs inside:

```
data/
```

---

### 6️⃣ Run the Application

```bash
streamlit run app.py
```

---

## 🧪 Usage

1. Click **"Update Vectors"**
   → Processes PDFs and creates embeddings

2. Enter a question in the input field

3. Click **"Get Answer"**
   → Retrieves relevant context and generates response

---

## 📸 Sample Output

<img src="assets/home.png" width="700">


<img src="assets/result.png" width="700">

---

## ⚠️ Notes

* First run may take time due to embedding generation
* Avoid re-running "Update Vectors" repeatedly (cost optimization)
* Ensure AWS credentials and model access are configured

---

## 💡 Key Concepts

* **RAG (Retrieval-Augmented Generation)**
* **Vector Databases (FAISS)**
* **Embeddings (Titan)**
* **LLMs (Nova Lite)**
* **Prompt Engineering**

---

## 📈 Future Improvements

* 🔹 Chat history (memory)
* 🔹 Source document display
* 🔹 File upload via UI
* 🔹 Deployment (AWS / Streamlit Cloud)
* 🔹 Advanced retrieval (MMR / Hybrid search)

---

## 📌 Resume Highlight

> Built a Retrieval-Augmented Generation (RAG) system using AWS Bedrock (Nova Lite), Titan embeddings, FAISS vector database, and Streamlit for real-time PDF-based question answering.

---

## 🤝 Contributing

Feel free to fork this repository and improve the project!

---

## 📜 License

This project is for educational purposes.
