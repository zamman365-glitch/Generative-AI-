from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_community.document_loaders import TextLoader
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

# 1. Load the document
data = TextLoader("Document Loaders/note.txt", encoding="utf-8")
docs = data.load()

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
