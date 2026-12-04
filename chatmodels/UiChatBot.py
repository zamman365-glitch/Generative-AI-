import streamlit as st
from dotenv import load_dotenv

load_dotenv()

from langchain.chat_models import init_chat_model
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

st.set_page_config(page_title="AI Mood Bot", page_icon="✻", layout="centered")

# ---------------------------------------------------------------
# Modes (same system prompts as the original script)
# ---------------------------------------------------------------
MODES = {
    1: {
        "name": "Angry",
        "emoji": "😡",
        "desc": "Rude, aggressive and zero patience.",
        "accent": "#C8553D",
        "prompt": "You are a angry AI agent.You respond very rude and agressively",
    },
    2: {
        "name": "Funny",
        "emoji": "😂",
        "desc": "Finds a joke in every single answer.",
        "accent": "#D97757",
        "prompt": "You are a funny AI agent. You respond in a humorous way and find jokes in every response",
    },
    3: {
        "name": "Sad",
        "emoji": "😢",
        "desc": "Melancholic, finds sadness in everything.",
        "accent": "#5B7C99",
        "prompt": "You are a sad AI agent. You respond in a melancholic way and find sadness in every response",
    },
}


@st.cache_resource
def get_model():
    return init_chat_model(
        "google_genai:gemini-3.5-flash-lite",
        temperature=1.0,
    )


model = get_model()


def extract_text(content):
    """Same response handling as the original script."""
    if isinstance(content, list):
        return "\n".join(
            block["text"] for block in content if block.get("type") == "text"
        )
    return content


# ---------------------------------------------------------------
# Session state
# ---------------------------------------------------------------
if "mode" not in st.session_state:
    st.session_state.mode = None
if "messages" not in st.session_state:
    st.session_state.messages = []
if "ended" not in st.session_state:
    st.session_state.ended = False


def choose_mode(key):
    st.session_state.mode = key
    st.session_state.messages = [SystemMessage(content=MODES[key]["prompt"])]
    st.session_state.ended = False


def reset_mode():
    st.session_state.mode = None
    st.session_state.messages = []
    st.session_state.ended = False


# ---------------------------------------------------------------
# Styling
# ---------------------------------------------------------------
accent = MODES[st.session_state.mode]["accent"] if st.session_state.mode else "#D97757"

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Lora:wght@400;500;600&family=Inter:wght@400;500;600&display=swap');

:root { --accent: __ACCENT__; --bg: #FAF9F5; --card: #FFFFFF; --soft: #F0EEE6;
        --border: #E6E3D8; --text: #3D3929; --muted: #83827D; }

html, body, .stApp, [data-testid="stAppViewContainer"] {
    background: var(--bg) !important;
    font-family: 'Inter', sans-serif;
    color: var(--text);
}
[data-testid="stHeader"] { background: transparent; }
#MainMenu, footer, [data-testid="stToolbar"], [data-testid="stDecoration"] { display: none !important; }
.block-container { max-width: 780px; padding-top: 2.5rem; padding-bottom: 7rem; }

p, li, span, label, div { color: var(--text); }

/* ---------- Hero ---------- */
.hero { text-align: center; margin: 1.5rem 0 2.2rem; }
.hero .star { font-size: 3rem; color: var(--accent); line-height: 1; }
.hero h1 { font-family: 'Lora', serif; font-weight: 500; font-size: 2.5rem;
           margin: .6rem 0 .4rem; color: var(--text); letter-spacing: -.5px; }
.hero p { color: var(--muted); font-size: 1.02rem; margin: 0; }

/* ---------- Mode cards ---------- */
.mode-card { background: var(--card); border: 1px solid var(--border); border-radius: 20px;
             padding: 1.6rem 1rem 1.2rem; text-align: center; min-height: 190px;
             box-shadow: 0 1px 2px rgba(0,0,0,.03); transition: all .2s ease; }
.mode-card:hover { transform: translateY(-4px); box-shadow: 0 10px 28px rgba(61,57,41,.10);
                   border-color: var(--accent); }
.mode-card .emoji { font-size: 2.6rem; margin-bottom: .4rem; }
.mode-card .name { font-family: 'Lora', serif; font-size: 1.3rem; font-weight: 600; color: var(--text); }
.mode-card .desc { font-size: .85rem; color: var(--muted); margin-top: .35rem; line-height: 1.4; }

/* ---------- Buttons ---------- */
.stButton > button {
    width: 100%; border-radius: 12px; border: 1px solid var(--border);
    background: var(--card); color: var(--text); font-weight: 500;
    padding: .55rem 1rem; transition: all .15s ease;
}
.stButton > button:hover { background: var(--accent); color: #fff; border-color: var(--accent); }
.stButton > button:hover p { color: #fff; }
.stButton > button:focus:not(:active) { border-color: var(--accent); color: var(--text); }

/* ---------- Chat header ---------- */
.chat-title { display: flex; align-items: center; gap: .7rem; }
.chat-title .star { color: var(--accent); font-size: 1.7rem; }
.chat-title .t { font-family: 'Lora', serif; font-size: 1.5rem; font-weight: 500; }
.badge { display: inline-block; padding: .2rem .75rem; border-radius: 999px; font-size: .78rem;
         font-weight: 600; background: var(--accent); color: #fff !important; margin-left: .3rem; }
.divider { height: 1px; background: var(--border); margin: .9rem 0 1rem; }

/* ---------- Empty state ---------- */
.empty { text-align: center; margin: 3.5rem 0; }
.empty .emoji { font-size: 3.2rem; }
.empty h3 { font-family: 'Lora', serif; font-weight: 500; font-size: 1.6rem; margin: .5rem 0 .3rem; }
.empty p { color: var(--muted); margin: 0; }

/* ---------- Chat messages ---------- */
[data-testid="stChatMessage"] { background: transparent; padding: .8rem 0; gap: .9rem; }
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) {
    background: var(--soft); border-radius: 18px; padding: .9rem 1.1rem; }
[data-testid^="stChatMessageAvatar"] { background: var(--card); border: 1px solid var(--border);
    border-radius: 50%; }
[data-testid="stChatMessage"] p { font-size: 1rem; line-height: 1.7; }

/* ---------- Chat input ---------- */
[data-testid="stBottom"] > div { background: var(--bg) !important; }
[data-testid="stChatInput"] { background: var(--card); border: 1px solid var(--border);
    border-radius: 22px; box-shadow: 0 4px 18px rgba(61,57,41,.07); }
[data-testid="stChatInput"]:focus-within { border-color: var(--accent); }
[data-testid="stChatInput"] textarea { color: var(--text); font-family: 'Inter', sans-serif; }
[data-testid="stChatInput"] button { background: var(--accent); border-radius: 12px; }
[data-testid="stChatInput"] button svg { fill: #fff; }

.foot { text-align: center; color: var(--muted); font-size: .78rem; margin-top: 2rem; }
</style>
"""
st.markdown(CSS.replace("__ACCENT__", accent), unsafe_allow_html=True)

# ---------------------------------------------------------------
# Screen 1: choose a mode
# ---------------------------------------------------------------
if st.session_state.mode is None:
    st.markdown(
        """
        <div class="hero">
            <div class="star">✻</div>
            <h1>Choose your AI mode</h1>
            <p>Pick a personality and start chatting.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    cols = st.columns(3, gap="medium")
    for col, (key, m) in zip(cols, MODES.items()):
        with col:
            st.markdown(
                f"""
                <div class="mode-card">
                    <div class="emoji">{m['emoji']}</div>
                    <div class="name">{m['name']}</div>
                    <div class="desc">{m['desc']}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            st.button(
                f"Select {m['name']}",
                key=f"mode_{key}",
                on_click=choose_mode,
                args=(key,),
            )

    st.markdown('<div class="foot">Type 0 inside the chat to exit</div>', unsafe_allow_html=True)

# ---------------------------------------------------------------
# Screen 2: chat
# ---------------------------------------------------------------
else:
    mode = MODES[st.session_state.mode]

    head, btn = st.columns([4, 1.3], vertical_alignment="center")
    with head:
        st.markdown(
            f"""
            <div class="chat-title">
                <span class="star">✻</span>
                <span class="t">AI Mood Bot</span>
                <span class="badge">{mode['emoji']} {mode['name']} mode</span>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with btn:
        st.button("Change mode", on_click=reset_mode)

    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

    visible = [m for m in st.session_state.messages if not isinstance(m, SystemMessage)]

    if not visible and not st.session_state.ended:
        st.markdown(
            f"""
            <div class="empty">
                <div class="emoji">{mode['emoji']}</div>
                <h3>Welcome!</h3>
                <p>Say something to start. Type 0 to exit the application.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    # Render history
    for msg in visible:
        if isinstance(msg, HumanMessage):
            with st.chat_message("user", avatar="🧑"):
                st.markdown(msg.content)
        elif isinstance(msg, AIMessage):
            with st.chat_message("assistant", avatar=mode["emoji"]):
                st.markdown(extract_text(msg.content))

    if st.session_state.ended:
        with st.chat_message("assistant", avatar=mode["emoji"]):
            st.markdown("Goodbye!")

    # Input
    prompt = st.chat_input("You: ", disabled=st.session_state.ended)

    if prompt:
        if prompt == "0":
            st.session_state.ended = True
            st.rerun()

        # Store and show user message
        st.session_state.messages.append(HumanMessage(content=prompt))
        with st.chat_message("user", avatar="🧑"):
            st.markdown(prompt)

        # Generate response
        with st.chat_message("assistant", avatar=mode["emoji"]):
            with st.spinner("Thinking..."):
                response = model.invoke(st.session_state.messages)
            st.markdown(extract_text(response.content))

        # Store AI response
        st.session_state.messages.append(AIMessage(content=response.content))
        