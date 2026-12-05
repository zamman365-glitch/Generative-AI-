import json
import re

import streamlit as st
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

# --------------------------------------------------------------------------
# Page configuration
# --------------------------------------------------------------------------
st.set_page_config(
    page_title="Movie Information Extractor",
    page_icon="🎬",
    layout="wide",
)

st.markdown(
    """
    <style>
        .block-container {padding-top: 2rem; max-width: 1100px;}
        .app-title {font-size: 2.1rem; font-weight: 700; margin-bottom: 0;}
        .app-subtitle {color: #6b7280; margin-top: 0.2rem; margin-bottom: 1.5rem;}
        .label {font-size: 0.78rem; text-transform: uppercase; letter-spacing: 0.05em;
                color: #6b7280; margin-bottom: 0.1rem;}
        .value {font-size: 1.05rem; font-weight: 600; margin-bottom: 1rem;}
        .tag {display: inline-block; padding: 0.2rem 0.7rem; margin: 0 0.35rem 0.4rem 0;
              border-radius: 999px; background: rgba(99,102,241,0.12);
              border: 1px solid rgba(99,102,241,0.35); font-size: 0.85rem;}
        .summary-box {padding: 1rem 1.25rem; border-left: 4px solid #6366f1;
                      background: rgba(99,102,241,0.07); border-radius: 6px;
                      line-height: 1.6;}
        #MainMenu, footer {visibility: hidden;}
    </style>
    """,
    unsafe_allow_html=True,
)

# --------------------------------------------------------------------------
# LLM + prompt (unchanged logic)
# --------------------------------------------------------------------------
SYSTEM_PROMPT = """
You are an expert information extraction assistant.

Your task is to analyze the given paragraph and extract
all useful and relevant information accurately.

Follow these rules:

1. Extract information only from the provided text.
2. Never make up or assume missing information.
3. If information is unavailable, return null.
4. Keep actor names and character names separate.
5. Generate a concise summary in 3-5 sentences.
6. Return valid JSON only.

Extract the following:

- Movie title
- Release year
- Release status
- Director
- Production company
- Genres
- Movie type
- Main cast
- Supporting cast
- Main protagonist
- Main antagonist
- Important characters
- Story setting
- Source material
- Main storyline
- Major events
- Central conflict
- Ending
- Themes
- Key highlights
- Quick summary
- Keywords

Return the result using this JSON structure:

{{
    "movie_title": "",
    "release_year": null,
    "release_status": "",
    "director": "",
    "production_company": "",
    "genres": [],
    "movie_type": "",
    "main_cast": [
        {{
            "actor": "",
            "character": ""
        }}
    ],
    "supporting_cast": [],
    "main_protagonist": "",
    "main_antagonist": "",
    "important_characters": [],
    "setting": "",
    "source_material": "",
    "main_storyline": "",
    "major_events": [],
    "central_conflict": "",
    "ending": "",
    "themes": [],
    "key_highlights": [],
    "quick_summary": "",
    "keywords": []
}}
"""

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", SYSTEM_PROMPT),
        (
            "human",
            """
            Extract useful information from the following paragraph:

            {paragraph}
            """,
        ),
    ]
)


@st.cache_resource
def get_model():
    return ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite", temperature=0.7)


def extract_info(paragraph: str) -> str:
    final_prompt = prompt.invoke({"paragraph": paragraph})
    response = get_model().invoke(final_prompt)
    content = response.content

    # Some model versions return a list of content blocks instead of a string
    if isinstance(content, list):
        content = "".join(
            block.get("text", "") if isinstance(block, dict) else str(block)
            for block in content
        )
    return content


def parse_json(text: str):
    cleaned = re.sub(r"^```(?:json)?\s*|\s*```$", "", text.strip(), flags=re.IGNORECASE)
    return json.loads(cleaned)


# --------------------------------------------------------------------------
# Rendering helpers
# --------------------------------------------------------------------------
def is_empty(value):
    return value in (None, "", [], {})


def field(label: str, value):
    shown = "—" if is_empty(value) else value
    st.markdown(
        f'<div class="label">{label}</div><div class="value">{shown}</div>',
        unsafe_allow_html=True,
    )


def tags(label: str, items):
    st.markdown(f'<div class="label">{label}</div>', unsafe_allow_html=True)
    if is_empty(items):
        st.markdown('<div class="value">—</div>', unsafe_allow_html=True)
        return
    html = "".join(f'<span class="tag">{i}</span>' for i in items)
    st.markdown(html + "<div style='margin-bottom:0.8rem'></div>", unsafe_allow_html=True)


def text_block(label: str, value):
    st.markdown(f"**{label}**")
    st.write("—" if is_empty(value) else value)


def bullets(label: str, items):
    st.markdown(f"**{label}**")
    if is_empty(items):
        st.write("—")
        return
    for item in items:
        st.markdown(f"- {item}")


def stringify(items):
    """Make list items printable even if the model returns dicts."""
    out = []
    for i in items or []:
        if isinstance(i, dict):
            out.append(" — ".join(str(v) for v in i.values() if v))
        else:
            out.append(str(i))
    return out


def render_results(data: dict):
    # Header
    title = data.get("movie_title") or "Untitled"
    st.markdown(f"## {title}")

    # Summary
    st.markdown(
        f'<div class="summary-box">{data.get("quick_summary") or "No summary available."}</div>',
        unsafe_allow_html=True,
    )
    st.write("")

    tab_overview, tab_cast, tab_story, tab_insights, tab_json = st.tabs(
        ["Overview", "Cast & Characters", "Story", "Insights", "JSON"]
    )

    with tab_overview:
        c1, c2, c3 = st.columns(3)
        with c1:
            field("Release Year", data.get("release_year"))
            field("Director", data.get("director"))
        with c2:
            field("Release Status", data.get("release_status"))
            field("Production Company", data.get("production_company"))
        with c3:
            field("Movie Type", data.get("movie_type"))
            field("Source Material", data.get("source_material"))
        tags("Genres", stringify(data.get("genres")))
        field("Setting", data.get("setting"))

    with tab_cast:
        st.markdown("**Main Cast**")
        main_cast = data.get("main_cast")
        if is_empty(main_cast):
            st.write("—")
        else:
            rows = [
                {
                    "Actor": (m.get("actor") or "—") if isinstance(m, dict) else str(m),
                    "Character": (m.get("character") or "—") if isinstance(m, dict) else "—",
                }
                for m in main_cast
            ]
            st.dataframe(rows, use_container_width=True, hide_index=True)

        st.write("")
        c1, c2 = st.columns(2)
        with c1:
            field("Main Protagonist", data.get("main_protagonist"))
        with c2:
            field("Main Antagonist", data.get("main_antagonist"))
        tags("Supporting Cast", stringify(data.get("supporting_cast")))
        tags("Important Characters", stringify(data.get("important_characters")))

    with tab_story:
        text_block("Main Storyline", data.get("main_storyline"))
        st.write("")
        text_block("Central Conflict", data.get("central_conflict"))
        st.write("")
        bullets("Major Events", stringify(data.get("major_events")))
        st.write("")
        text_block("Ending", data.get("ending"))

    with tab_insights:
        tags("Themes", stringify(data.get("themes")))
        bullets("Key Highlights", stringify(data.get("key_highlights")))
        st.write("")
        tags("Keywords", stringify(data.get("keywords")))

    with tab_json:
        st.json(data)


# --------------------------------------------------------------------------
# App layout
# --------------------------------------------------------------------------
st.markdown('<div class="app-title">🎬 Movie Information Extractor</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="app-subtitle">Paste a paragraph about a movie and get structured details extracted instantly.</div>',
    unsafe_allow_html=True,
)

paragraph = st.text_area(
    "Paragraph",
    height=220,
    placeholder="Paste a movie description, review, or article excerpt here...",
    label_visibility="collapsed",
)

extract = st.button("Extract Information", type="primary", use_container_width=True)

if extract:
    if not paragraph.strip():
        st.warning("Please enter a paragraph before extracting.")
    else:
        with st.spinner("Analyzing text..."):
            try:
                raw = extract_info(paragraph)
            except Exception as e:
                st.error(f"Something went wrong while contacting the model: {e}")
                st.stop()

        st.divider()
        try:
            render_results(parse_json(raw))
        except (json.JSONDecodeError, TypeError):
            st.error("The model did not return valid JSON. Raw output is shown below.")
            st.code(raw)

            