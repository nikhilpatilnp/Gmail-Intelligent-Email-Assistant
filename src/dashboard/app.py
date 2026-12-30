import streamlit as st
import requests

st.set_page_config(page_title="Spidey AI", page_icon="🕷️", layout="wide")

API_URL = "http://127.0.0.1:8000/ask"

# -------------------------------------------------
# SPIDER-MAN THEME
# -------------------------------------------------
st.markdown("""
<style>
/* Background with a web in the top-right corner */
.stApp {
    background:
        repeating-radial-gradient(circle at 100% 0, transparent 0 38px, rgba(255,255,255,.05) 39px 40px),
        repeating-conic-gradient(from 0deg at 100% 0, rgba(255,255,255,.05) 0 .25deg, transparent .25deg 11.25deg),
        radial-gradient(circle at 0 100%, rgba(230,36,53,.22), transparent 45%),
        linear-gradient(135deg, #070b16, #13233f);
    color: #fff;
}
header[data-testid="stHeader"] { background: transparent; height: 2.5rem; }
footer { visibility: hidden; }
.block-container { padding: 2.2rem 1.5rem .5rem; max-width: 1200px; }

/* Title */
.title {
    font-size: 26px; font-weight: 800; letter-spacing: 2px; color: #ff3b4a;
    text-shadow: 2px 2px 0 #1d4ed8; line-height: 1.2;
}
.subtitle { color: #9db5d8; font-size: 13px; margin-bottom: 4px; }
.label { color: #ff5663; font-size: 14px; font-weight: 700; margin: 2px 0; }

/* All buttons */
.stElementContainer:has(.stButton), .stElementContainer:has(.stFormSubmitButton),
.stButton, .stButton > div, .stFormSubmitButton, .stFormSubmitButton > div,
.stTooltipIcon, .stTooltipHoverTarget { width: 100% !important; }
.stButton button, .stFormSubmitButton button {
    position: relative; overflow: hidden; width: 100%;
    min-height: 44px; padding: 4px 10px;
    background: linear-gradient(135deg, #172943, #1b3158);
    color: #fff; border: 1px solid rgba(230,36,53,.7); border-radius: 10px;
    transition: transform .15s, box-shadow .2s, background .2s;
}
.stButton button p, .stFormSubmitButton button p {
    font-size: 13px; font-weight: 600;
}
/* Hover: lift and red glow */
.stButton button:hover, .stFormSubmitButton button:hover {
    background: linear-gradient(135deg, #e62435, #a3101f);
    color: #fff; border-color: #ff6b75;
    transform: translateY(-3px);
    box-shadow: 0 6px 18px rgba(230,36,53,.55);
}
/* Click: web burst and press down */
.stButton button::after, .stFormSubmitButton button::after {
    content: "🕸️"; position: absolute; top: 50%; left: 50%;
    font-size: 40px; opacity: 0; pointer-events: none;
    transform: translate(-50%, -50%) scale(3);
    transition: transform .5s, opacity .6s;
}
.stButton button:active, .stFormSubmitButton button:active {
    transform: scale(.94); box-shadow: 0 0 0 4px rgba(230,36,53,.35); color: #fff;
}
.stButton button:active::after, .stFormSubmitButton button:active::after {
    opacity: .9; transform: translate(-50%, -50%) scale(.3); transition: 0s;
}

/* Input form */
div[data-testid="stForm"] { border: none; padding: 0; }
div[data-testid="stTextInput"] div[data-baseweb="input"],
div[data-testid="stTextInput"] div[data-baseweb="base-input"] {
    background: #17243a; border-color: transparent;
}
div[data-testid="stTextInput"] input {
    background: #17243a; color: #fff; font-size: 13px;
    border: 1px solid #e62435; border-radius: 8px;
}
div[data-testid="stTextInput"] input::placeholder { color: #8ea3c4; }

/* Response panel: fills the screen height and scrolls inside */
.st-key-response_panel {
    height: calc(100vh - 165px) !important; flex: none !important;
    flex-wrap: nowrap; overflow-y: auto;
    background: rgba(18,31,54,.92); border: 1px solid #31517d;
    border-top: 3px solid #e62435; border-radius: 12px; padding: 14px;
}
.st-key-response_panel p, .st-key-response_panel li,
.st-key-response_panel td, .st-key-response_panel th { font-size: 13px; color: #e8eefc; }
.st-key-response_panel h1, .st-key-response_panel h2,
.st-key-response_panel h3 { font-size: 16px; color: #ff5663; }

/* Sidebar */
section[data-testid="stSidebar"] { background: #0e192c; border-right: 1px solid #31517d; }
section[data-testid="stSidebar"] p, section[data-testid="stSidebar"] li {
    font-size: 12.5px; color: #dbe6fb;
}
</style>
""", unsafe_allow_html=True)

# -------------------------------------------------
# SIDEBAR
# -------------------------------------------------
with st.sidebar:
    st.markdown("<div class='title'>🕷️ SPIDEY AI</div>", unsafe_allow_html=True)
    st.markdown("""
**📖 How to use**
1. Click a quick action
2. Or type your own request
3. Read the answer on the right

**💡 Examples**
- Find emails from a sender
- Summarize an important email
- Search for a specific subject

*With great emails comes great responsibility* 🕸️
""")

# -------------------------------------------------
# HEADER
# -------------------------------------------------
st.markdown(
    "<div class='title'>🕷️ SPIDEY AI</div>"
    "<div class='subtitle'>Your Friendly Neighborhood Email Assistant</div>",
    unsafe_allow_html=True,
)

left, right = st.columns([2, 3], gap="medium")
selected_query = None

# -------------------------------------------------
# LEFT: QUICK ACTIONS + CUSTOM REQUEST
# -------------------------------------------------
quick_actions = [
    ("📩 Recent emails", "Show my 10 recent emails"),
    ("📬 Unread", "Show my unread emails"),
    ("⭐ Important", "Show my important emails"),
    ("📅 Today", "Show today's emails"),
    ("🚨 Needs reply", "Show emails requiring a reply"),
    ("📊 Saved analyses", "Show my saved email analyses"),
]

with left:
    st.markdown("<div class='label'>⚡ Quick Actions</div>", unsafe_allow_html=True)
    cols = st.columns(2)
    for index, (label, query) in enumerate(quick_actions):
        with cols[index % 2]:
            if st.button(label, key=f"action_{index}", help=query):
                selected_query = query

    st.markdown("<div class='label'>💬 Ask Spidey</div>", unsafe_allow_html=True)
    with st.form("custom_request"):
        custom_query = st.text_input(
            "Your request",
            placeholder="Ask anything about your Gmail...",
            label_visibility="collapsed",
        )
        submitted = st.form_submit_button("🕸️ Send Request")

    if submitted and custom_query.strip():
        selected_query = custom_query.strip()

# -------------------------------------------------
# RIGHT: RESPONSE (stays on screen)
# -------------------------------------------------
with right:
    st.markdown("<div class='label'>🧠 Spidey's Response</div>", unsafe_allow_html=True)

    with st.container(key="response_panel"):
        if selected_query:
            with st.spinner("Spidey is checking your inbox..."):
                try:
                    response = requests.post(
                        API_URL, json={"query": selected_query}, timeout=300
                    )
                    response.raise_for_status()
                    st.session_state.answer = response.json()["response"]
                    st.session_state.query = selected_query
                    st.session_state.pop("error", None)
                except requests.RequestException:
                    st.session_state.error = (
                        "Unable to connect to the AI backend. "
                        "Please make sure FastAPI is running."
                    )
                except (KeyError, ValueError):
                    st.session_state.error = "The backend returned an unexpected response."

        if "error" in st.session_state:
            st.error(st.session_state.error)
        elif "answer" in st.session_state:
            st.caption(f"You asked: {st.session_state.query}")
            st.write(st.session_state.answer)
        else:
            st.write("🕸️ Pick a quick action or ask a question. Your answer will appear here.")