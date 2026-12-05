from langchain_community.document_loaders import TextLoader


data = TextLoader("Document Loaders/note.txt")

docs = data.load()

print(len(docs))
