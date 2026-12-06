# from dotenv import load_dotenv
# from langchain_google_genai import ChatGoogleGenerativeAI
# from langchain_community.vectorstores import Chroma
# from langchain_core.prompts import ChatPromptTemplate
# from langchain_huggingface import HuggingFaceEmbeddings


# load_dotenv()


# embeddings_model = HuggingFaceEmbeddings(
#     model_name="sentence-transformers/all-MiniLM-L6-v2"
# )
# # Load existing Chroma vector database
# vector_store = Chroma(
#     persist_directory="chroma_db",
#     embedding_function=embeddings_model
# )

# # Create retriever
# retriever = vector_store.as_retriever(
#     search_type="mmr",
#     search_kwargs={
#         "k": 3,
#         "fetch_k": 10,
#         "lambda_mult": 0.5
#     }
# )

# # Initialize Gemini LLM
# llm = ChatGoogleGenerativeAI(
#     model="gemini-3.5-flash-lite",
#     temperature=0
# )

# # Prompt template
# prompt = ChatPromptTemplate.from_messages(
#     [
#         (
#             "system",
#             """
#             You are a helpful AI assistant.
#             Use only the provided context to answer the question.
#             If the answer is not present in the context,
#             say: "I Could Not Find The Answer In The Document."
#             """
#         ),
#         (
#             "human",
#             """
#             Context:
#             {context}

#             Question:
#             {question}
#             """
#         )
#     ]
# )

# print("RAG System Created")
# print("Press 0 to exit")

# while True:

#     query = input("\nEnter your question: ")

#     if query == "0":
#         print("Exiting...")
#         break

#     # Retrieve relevant documents
#     docs = retriever.invoke(query)

#     # Combine retrieved chunks
#     context = "\n\n".join(
#         [doc.page_content for doc in docs]
#     )

#     # Create final prompt
#     final_prompt = prompt.invoke({
#         "context": context,
#         "question": query
#     })

#     # Generate answer
#     response = llm.invoke(final_prompt)

#     print(f"\nAI Answer: {response.content}")



# ChatGpt wala code


from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_chroma import Chroma
from langchain_core.prompts import ChatPromptTemplate
from langchain_huggingface import HuggingFaceEmbeddings

load_dotenv()

# 1. Load Hugging Face embedding model
embeddings_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# 2. Load existing Chroma vector database
vector_store = Chroma(
    persist_directory="chroma_db",
    embedding_function=embeddings_model
)

# 3. Create retriever
retriever = vector_store.as_retriever(
    search_type="mmr",
    search_kwargs={
        "k": 5,
        "fetch_k": 15,
        "lambda_mult": 0.5
    }
)

# 4. Initialize Gemini LLM
llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite"
)

# 5. Create prompt template
prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
            You are an expert educational AI assistant.

            Your task is to answer the user's question using
            the provided document context.

            Follow these instructions:

            1. Give accurate, detailed, and well-explained answers.
            2. Explain technical concepts in simple language.
            3. Use headings and bullet points wherever appropriate.
            4. Include examples when they are supported by the context.
            5. Do not give unnecessarily short answers.
            6. Do not make up facts or use outside knowledge.
            7. If the answer is not available in the context,
               clearly say:
               "I could not find the answer in the document."

            Answer only using the provided context.
            """
        ),
        (
            "human",
            """
            DOCUMENT CONTEXT:
            {context}

            USER QUESTION:
            {question}

            Provide a clear and properly structured answer.
            """
        )
    ]
)

print("\n========== RAG SYSTEM CREATED ==========")
print("Ask questions about your PDF.")
print("Type 0 to exit.")

# 6. Chat loop
while True:

    query = input("\nEnter your question: ").strip()

    if query == "0":
        print("Exiting RAG System...")
        break

    if not query:
        print("Please enter a question.")
        continue

    try:
        # Retrieve relevant documents
        docs = retriever.invoke(query)

        if not docs:
            print("\nAI Answer: I could not find the answer in the document.")
            continue

        # Combine retrieved chunks
        context = "\n\n".join(
            [doc.page_content for doc in docs]
        )

        # Create final prompt
        final_prompt = prompt.invoke({
            "context": context,
            "question": query
        })

        # Generate answer
        response = llm.invoke(final_prompt)

        # Display clean text response
        print("\n========== AI ANSWER ==========\n")
        print(response.text)

        print("\n==============================")

    except Exception as e:
        print("\nAn error occurred:", str(e))
