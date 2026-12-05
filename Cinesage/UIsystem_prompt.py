import os
from typing import List, Optional

import streamlit as st
from dotenv import load_dotenv
from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from pydantic import BaseModel

load_dotenv()


# ---------- Schema ----------
class Movie(BaseModel):
    title: str
    release_year: Optional[int] = None
    genre: List[str]
    director: Optional[str] = None
    cast: List[str]
    rating: Optional[float] = None
    summary: str


parser = PydanticOutputParser(pydantic_object=Movie)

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


# ---------- Logic (same flow as your script) ----------
def run_extraction(para: str, model_name: str, temperature: float) -> Movie:
    model = ChatGoogleGenerativeAI(model=model_name, temperature=temperature)

    final_prompt = prompt.invoke({
        "paragraph": para,
        "format_instructions": parser.get_format_instructions(),
    })

    response = model.invoke(final_prompt)
    content = response.content

    if isinstance(content, list):
        content = "".join(
            block["text"]
            for block in content
            if isinstance(block, dict) and block.get("type") == "text"
        )

    return parser.parse(content)


# ---------- Page ----------
st.set_page_config(page_title="Movie Info Extractor", page_icon="🎬", layout="centered")
st.title("🎬 Movie Info Extractor")
st.caption("Paste a paragraph about a movie and get structured details back.")

with st.sidebar:
    st.header("Settings")
    model_name = st.text_input("Model", value="gemini-3.5-flash-lite")
    temperature = st.slider("Temperature", 0.0, 1.0, 0.7, 0.05)
    api_key = st.text_input(
        "Google API key (optional)",
        type="password",
        help="Leave empty to use GOOGLE_API_KEY from your .env file.",
    )
    if api_key:
        os.environ["GOOGLE_API_KEY"] = api_key

EXAMPLE = (
    "Inception, released in 2010 and directed by Christopher Nolan, is a sci-fi "
    "thriller starring Leonardo DiCaprio, Joseph Gordon-Levitt and Elliot Page. "
    "A thief who steals secrets through dream-sharing is offered a chance to "
    "have his criminal record erased if he can plant an idea in a target's mind. "
    "It holds an 8.8 rating on IMDb."
)

if "para" not in st.session_state:
    st.session_state.para = ""


def set_example():
    st.session_state.para = EXAMPLE


def clear_text():
    st.session_state.para = ""


c1, c2, _ = st.columns([1, 1, 3])
c1.button("Use example", on_click=set_example)
c2.button("Clear", on_click=clear_text)

para = st.text_area(
    "Give your paragraph",
    key="para",
    height=180,
    placeholder="Paste a paragraph describing a movie...",
)

if st.button("Extract", type="primary", use_container_width=True):
    if not para.strip():
        st.warning("Please enter a paragraph first.")
    elif not os.getenv("GOOGLE_API_KEY"):
        st.error("No GOOGLE_API_KEY found. Add it to your .env file or the sidebar.")
    else:
        try:
            with st.spinner("Extracting..."):
                result = run_extraction(para, model_name, temperature)
            st.session_state.result = result
        except Exception as e:
            st.session_state.pop("result", None)
            st.error(f"Something went wrong: {e}")

# ---------- Output ----------
result: Optional[Movie] = st.session_state.get("result")

if result:
    st.divider()

    year = f" ({result.release_year})" if result.release_year else ""
    st.header(f"{result.title}{year}")          # result.title
    st.markdown(f"**Director:** {result.director or 'Not mentioned'}")  # result.director

    m1, m2, m3 = st.columns(3)
    m1.metric("Rating", result.rating if result.rating is not None else "N/A")
    m2.metric("Genres", len(result.genre))
    m3.metric("Cast size", len(result.cast))

    st.markdown("**Genres**")
    st.markdown(" ".join(f"`{g}`" for g in result.genre) if result.genre else "Not mentioned")

    st.markdown("**Cast**")
    if result.cast:
        for actor in result.cast:
            st.markdown(f"- {actor}")
    else:
        st.write("Not mentioned")

    st.markdown("**Summary**")
    st.write(result.summary)

    tab_json, tab_repr = st.tabs(["JSON", "print(result)"])
    with tab_json:
        st.json(result.model_dump())
    with tab_repr:
        st.code(str(result), language="python")