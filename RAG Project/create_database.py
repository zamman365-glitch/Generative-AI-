#load pdf 
#split into chunks 
#create the embeddings 
#store into chroma 


from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_chroma import Chroma

load_dotenv()

# 1. Load PDF
data = PyPDFLoader("document loaders/deeplearning.pdf")
docs = data.load()

# 2. Split into chunks
splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)

chunks = splitter.split_documents(docs)

# 3. Create Google embeddings
embedding_model = GoogleGenerativeAIEmbeddings(
    model="gemini-embedding-001"
)

# 4. Store embeddings in Chroma
vectorstore = Chroma.from_documents(
    documents=chunks,
    embedding=embedding_model,
    persist_directory="chroma_db"
)

print("Successfully stored documents in Chroma!")
