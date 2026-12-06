# CharacterTextSplitter is used to split the text into smaller chunks based on a specified separator and chunk size. It allows for overlapping chunks to ensure that important context is not lost during the splitting process.


# from langchain_community.document_loaders import TextLoader
# from langchain_text_splitters import CharacterTextSplitter

# splitter = CharacterTextSplitter(
#     separator="\n\n",
#     chunk_overlap=1,
#     chunk_size=100,
#     length_function=len,
#     is_separator_regex=False,
# )

# data = TextLoader("Document Loaders/Notes_Splitter.txt")

# docs = data.load()

# chunks= splitter.split_documents(docs)

# print(chunks)





#2 Token splitter is used to split the text into smaller chunks based on a specified token limit. It allows for overlapping chunks to ensure that important context is not lost during the splitting process.

# from langchain_community.document_loaders import PyPDFLoader
# from langchain_text_splitters import TokenTextSplitter

# data = PyPDFLoader("Document Loaders/GRU.pdf")

# docs = data.load()

# splitter = TokenTextSplitter(
#     chunk_size=1000,
#     chunk_overlap=10,
    
#  )

# chunks = splitter.split_documents(docs)

# print(chunks[0].page_content)




#3 Splitting recursively 

# from langchain_community.document_loaders import PyPDFLoader
# from langchain_text_splitters import RecursiveCharacterTextSplitter

# data = PyPDFLoader("Document Loaders/GRU.pdf")

# docs = data.load()

# splitter = RecursiveCharacterTextSplitter(
#     chunk_size=1000,
#     chunk_overlap=10,
    
#  )

# chunks = splitter.split_documents(docs)

# print(chunks[0].page_content)



#4 
