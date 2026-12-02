
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from dotenv import load_dotenv

load_dotenv()


embeddings = GoogleGenerativeAIEmbeddings(
    model="models/gemini-embedding-001",
    dimension=64
)
texts=[
    "hello my name is Zamman"
    "And i love her"
    "she is mine "
]
vector = embeddings.embed_documents(texts)

print(vector)

