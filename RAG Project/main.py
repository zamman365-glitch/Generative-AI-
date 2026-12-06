from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_community.document_loaders import TextLoader
from langchain_core.prompts import ChatPromptTemplate
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter  

load_dotenv()

# 1. Load the document
data = PyPDFLoader("Document Loaders/deeplearning.pdf")
docs = data.load()

splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)

chunks = splitter.split_documents(docs)


# 2. Create the prompt template
template = ChatPromptTemplate.from_messages([
    ("system", "You are an AI that summarizes the text."),
    ("human", "{data}")
])

# 3. Initialize the LLM
model = init_chat_model("google_genai:gemini-3.5-flash-lite")

# 4. Pass document content into the prompt
prompt = template.format_prompt(
    data=docs[0].page_content
)

# 5. Generate the response
response = model.invoke(prompt)

# 6. Print the summary
print(response.content)
