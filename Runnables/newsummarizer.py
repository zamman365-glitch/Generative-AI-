from dotenv import load_dotenv
from langchain_community.tools.tavily_search import TavilySearchResults
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser


load_dotenv()

search_tool = TavilySearchResults(max_results=5)

llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

prompt=ChatPromptTemplate.from_template(
    """
You are a helpful AI assistant

summarize the following news into clear bullet points
{news}
"""
)


chain = prompt | llm | StrOutputParser()

news_result = search_tool.run("Latest AI news of 2026")


result = chain.invoke({"news": news_result})

print(result)
