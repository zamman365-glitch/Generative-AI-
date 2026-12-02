
from langchain_huggingface import HuggingFaceEmbeddings

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

texts = [
    "I am learning Generative AI",
    "I am learning Machine Learning",
    "Python is a programming language"
]

# Convert multiple documents into vectors
vector = embeddings.embed_documents(texts)

print(vector)
print("Total documents:", len(vector))
print("Vector dimensions:", len(vector[0]))
