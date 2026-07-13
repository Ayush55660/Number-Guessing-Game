import random

import streamlit as st

# =====================================================================
# PAGE CONFIG
# =====================================================================
st.set_page_config(
    page_title="Guess the Number",
    page_icon="🎯",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# =====================================================================
# GAME STATE
# =====================================================================
if "secret" not in st.session_state:
    st.session_state.secret = random.randint(1, 100)
    st.session_state.attempts = 0
    st.session_state.history = []      # list of (guess, feedback)
    st.session_state.won = False


def new_game():
    st.session_state.secret = random.randint(1, 100)
    st.session_state.attempts = 0
    st.session_state.history = []
    st.session_state.won = False


def make_guess(n: int):
    st.session_state.attempts += 1
    secret = st.session_state.secret

    if n == secret:
        st.session_state.won = True
        feedback = "won"
    elif n < secret:
        feedback = "higher"
    else:
        feedback = "lower"

    st.session_state.history.append((n, feedback))


# =====================================================================
# STYLE — neon arcade "hot & cold" theme
# =====================================================================
NEON_PINK = "#FF3E9D"
NEON_CYAN = "#3EF7FF"
NEON_YELLOW = "#FFE156"
BG_DEEP = "#0B0B1F"
PANEL = "#151530"

st.markdown(
    f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Fredoka:wght@500;600;700&family=JetBrains+Mono:wght@400;600;700&display=swap');

    .stApp {{
        background:
            radial-gradient(900px 500px at 50% -10%, #241a4a 0%, {BG_DEEP} 55%),
            {BG_DEEP};
        color: #EAE8FF;
    }}

    html, body, [class*="css"] {{
        font-family: 'Fredoka', sans-serif;
    }}

    #MainMenu, footer {{ visibility: hidden; }}

    /* ---------- Title ---------- */
    .game-title {{
        text-align: center;
        font-family: 'Fredoka', sans-serif;
        font-weight: 700;
        font-size: 2.6rem;
        background: linear-gradient(90deg, {NEON_CYAN}, {NEON_PINK});
        -webkit-background-clip: text;
        background-clip: text;
        color: transparent;
        margin-bottom: 0.1rem;
        letter-spacing: 0.01em;
    }}
    .game-sub {{
        text-align: center;
        color: #A9A6D6;
        font-size: 1rem;
        margin-bottom: 1.6rem;
    }}

    /* ---------- Panel card ---------- */
    .panel {{
        background: {PANEL};
        border: 1px solid rgba(62,247,255,0.18);
        border-radius: 18px;
        padding: 1.8rem 1.8rem 1.4rem 1.8rem;
        box-shadow: 0 0 40px rgba(62,247,255,0.06), 0 18px 40px rgba(0,0,0,0.4);
        margin-bottom: 1.4rem;
    }}

    /* ---------- Stat row ---------- */
    .stat-row {{
        display: flex;
        gap: 1rem;
        margin-bottom: 1.2rem;
    }}
    .stat {{
        flex: 1;
        background: rgba(255,255,255,0.03);
        border: 1px solid rgba(255,255,255,0.08);
        border-radius: 12px;
        padding: 0.9rem 1rem;
        text-align: center;
    }}
    .stat-label {{
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.68rem;
        letter-spacing: 0.12em;
        text-transform: uppercase;
        color: #8B87BE;
    }}
    .stat-value {{
        font-family: 'JetBrains Mono', monospace;
        font-weight: 700;
        font-size: 1.7rem;
        margin-top: 0.15rem;
        color: {NEON_YELLOW};
    }}

    /* ---------- Feedback badge ---------- */
    .feedback {{
        text-align: center;
        font-family: 'Fredoka', sans-serif;
        font-weight: 600;
        font-size: 1.4rem;
        padding: 1rem;
        border-radius: 14px;
        margin-bottom: 1.2rem;
        animation: pop 0.25s ease;
    }}
    @keyframes pop {{
        0% {{ transform: scale(0.92); opacity: 0.4; }}
        100% {{ transform: scale(1); opacity: 1; }}
    }}
    .feedback-higher {{
        background: rgba(62,247,255,0.12);
        border: 1.5px solid {NEON_CYAN};
        color: {NEON_CYAN};
    }}
    .feedback-lower {{
        background: rgba(255,62,157,0.12);
        border: 1.5px solid {NEON_PINK};
        color: {NEON_PINK};
    }}
    .feedback-won {{
        background: rgba(255,225,86,0.14);
        border: 1.5px solid {NEON_YELLOW};
        color: {NEON_YELLOW};
    }}

    /* ---------- Guess history chips ---------- */
    .chip-row {{
        display: flex;
        flex-wrap: wrap;
        gap: 0.5rem;
        margin-top: 0.4rem;
    }}
    .chip {{
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.85rem;
        font-weight: 600;
        padding: 0.3rem 0.7rem;
        border-radius: 999px;
        border: 1px solid rgba(255,255,255,0.15);
        color: #EAE8FF;
    }}
    .chip-higher {{ border-color: {NEON_CYAN}; color: {NEON_CYAN}; }}
    .chip-lower {{ border-color: {NEON_PINK}; color: {NEON_PINK}; }}
    .chip-won {{ border-color: {NEON_YELLOW}; color: {NEON_YELLOW}; }}

    /* ---------- Inputs & buttons ---------- */
    div[data-baseweb="input"] input {{
        font-family: 'JetBrains Mono', monospace !important;
        font-size: 1.1rem !important;
    }}
    .stButton > button, .stFormSubmitButton > button {{
        background: linear-gradient(90deg, {NEON_PINK}, {NEON_CYAN});
        color: #0B0B1F;
        border: none;
        border-radius: 10px;
        font-weight: 700;
        font-family: 'Fredoka', sans-serif;
        padding: 0.6rem 1.4rem;
        transition: transform 0.12s ease;
    }}
    .stButton > button:hover, .stFormSubmitButton > button:hover {{
        transform: translateY(-2px);
    }}

    .app-footer {{
        text-align: center;
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.72rem;
        letter-spacing: 0.08em;
        color: #5F5B92;
        margin-top: 2rem;
    }}
    </style>
    """,
    unsafe_allow_html=True,
)

# =====================================================================
# HEADER
# =====================================================================
st.markdown('<div class="game-title">🎯 Guess the Number</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="game-sub">I\'m thinking of a number between 1 and 100. Can you find it?</div>',
    unsafe_allow_html=True,
)

# =====================================================================
# STATS
# =====================================================================
st.markdown(
    f"""
    <div class="stat-row">
        <div class="stat">
            <div class="stat-label">Attempts</div>
            <div class="stat-value">{st.session_state.attempts}</div>
        </div>
        <div class="stat">
            <div class="stat-label">Range</div>
            <div class="stat-value">1–100</div>
        </div>
        <div class="stat">
            <div class="stat-label">Status</div>
            <div class="stat-value">{"🏆 Won" if st.session_state.won else "🎲 Playing"}</div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# =====================================================================
# LATEST FEEDBACK
# =====================================================================
if st.session_state.history:
    last_guess, last_feedback = st.session_state.history[-1]
    if last_feedback == "won":
        st.markdown(
            f'<div class="feedback feedback-won">🎉 You got it! The number was <b>{st.session_state.secret}</b>, '
            f'guessed in {st.session_state.attempts} attempt(s).</div>',
            unsafe_allow_html=True,
        )
        st.balloons()
    elif last_feedback == "higher":
        st.markdown(
            f'<div class="feedback feedback-higher">⬆️ Go higher — {last_guess} was too low.</div>',
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            f'<div class="feedback feedback-lower">⬇️ Go lower — {last_guess} was too high.</div>',
            unsafe_allow_html=True,
        )

# =====================================================================
# GUESS FORM
# =====================================================================
st.markdown('<div class="panel">', unsafe_allow_html=True)

if not st.session_state.won:
    with st.form("guess_form", clear_on_submit=True):
        c1, c2 = st.columns([3, 1])
        with c1:
            guess_raw = st.text_input(
                "Your guess", placeholder="Enter a number between 1 and 100",
                label_visibility="collapsed",
            )
        with c2:
            submitted = st.form_submit_button("Guess!")

    if submitted:
        if not guess_raw.strip().isdigit():
            st.error("Please enter a whole number between 1 and 100.")
        else:
            guess_val = int(guess_raw.strip())
            if guess_val < 1 or guess_val > 100:
                st.error("Your guess must be between 1 and 100.")
            else:
                make_guess(guess_val)
                st.rerun()
else:
    st.success(f"You already found it! The number was **{st.session_state.secret}**.")

st.markdown("</div>", unsafe_allow_html=True)

# =====================================================================
# GUESS HISTORY
# =====================================================================
if st.session_state.history:
    st.markdown("**Guess history**")
    chips = ""
    for g, fb in st.session_state.history:
        css_class = {"higher": "chip-higher", "lower": "chip-lower", "won": "chip-won"}[fb]
        icon = {"higher": "⬆️", "lower": "⬇️", "won": "🎯"}[fb]
        chips += f'<span class="chip {css_class}">{icon} {g}</span>'
    st.markdown(f'<div class="chip-row">{chips}</div>', unsafe_allow_html=True)

# =====================================================================
# NEW GAME
# =====================================================================
st.markdown("<br>", unsafe_allow_html=True)
if st.button("🔄 New Game"):
    new_game()
    st.rerun()

st.markdown(
    '<div class="app-footer">GUESS THE NUMBER — built with Python &amp; Streamlit</div>',
    unsafe_allow_html=True,
)