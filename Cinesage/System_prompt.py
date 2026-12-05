
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from pydantic import BaseModel
from typing import List, Optional
from langchain_core.output_parsers import PydanticOutputParser

load_dotenv()


class Movie(BaseModel):
    title: str
    release_year: Optional[int] = None
    genre: List[str]
    director: Optional[str] = None
    cast: List[str]
    rating: Optional[float] = None
    summary: str


parser = PydanticOutputParser(pydantic_object=Movie)


model = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    temperature=0.7
)


prompt = ChatPromptTemplate.from_messages([
    ("system", """
    Extract movie information from the given paragraph.

    Follow the required output format strictly.
    Do not invent missing information.
    If information is unavailable, use null for optional fields
    and an empty list for list fields.

    {format_instructions}
    """),
    ("human", "{paragraph}")
])


para = input("Give your paragraph: ")


final_prompt = prompt.invoke({
    "paragraph": para,
    "format_instructions": parser.get_format_instructions()
})


response = model.invoke(final_prompt)

content = response.content

if isinstance(content, list):
    content = "".join(
        block["text"]
        for block in content
        if isinstance(block, dict) and block.get("type") == "text"
    )

result = parser.parse(content)

print(result)
print(result.title)
print(result.director)