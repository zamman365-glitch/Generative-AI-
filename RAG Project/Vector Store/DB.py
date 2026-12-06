from dotenv import load_dotenv
from langchain_chroma import Chroma
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_core.documents import Document

load_dotenv()

# 1. Create documents
docs = [
    Document(
        page_content="Python is widely used in Artificial Intelligence. It provides libraries like NumPy, Pandas, and Scikit-learn for machine learning and data analysis.",
        metadata={"source": "AI_Book"}
    ),
    Document(
        page_content="Pandas is a Python library used for data analysis and manipulation. It provides DataFrames and Series to organize, filter, and process structured data.",
        metadata={"source": "DataScience_Book"}
    ),
    Document(
        page_content="Neural networks are computational models inspired by the human brain. They consist of interconnected neurons and are widely used in deep learning applications.",
        metadata={"source": "DeepLearning_Book"}
    )
]

# 2. Initialize embedding model
embeddings_model = GoogleGenerativeAIEmbeddings(
    model="gemini-embedding-001"
)

# 3. Store documents in Chroma
vectorstore = Chroma.from_documents(
    documents=docs,
    embedding=embeddings_model,
    persist_directory="chroma_db"
)

result = vectorstore.similarity_search("what is use for data analysis?",k=2)

for r in result:
    print(r.page_content)
    print(r.metadata)


retriver = vectorstore.as_retriever()

docs = retriver.invoke("Explain deep learning")

for d in docs:
    print(d.page_content)
    print(d.metadata)