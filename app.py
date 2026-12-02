import random
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Hammad Ali Guessing Game",
    page_icon="🎯",
    layout="centered",
)

st.markdown(
    """
<style>
    .stApp {
        background: linear-gradient(180deg, #e8f4fc 0%, #d4ebf9 100%);
        color: #0f2942;
    }
    .game-header {
        background: #ffffff;
        border: 1px solid #b8d9f0;
        border-radius: 16px;
        padding: 14px 16px;
        margin-bottom: 12px;
        box-shadow: 0 4px 14px rgba(15, 41, 66, 0.06);
    }
    .game-title {
        font-size: 24px;
        font-weight: 800;
        color: #0b3c6d;
        margin: 0;
        line-height: 1.25;
    }
    .game-subtitle {
        font-size: 13px;
        color: #3d648a;
        margin-top: 4px;
    }
    .control-card {
        background: #ffffff;
        border: 1px solid #c2def2;
        border-radius: 14px;
        padding: 10px 12px;
        box-shadow: 0 2px 8px rgba(15, 41, 66, 0.04);
        margin-bottom: 8px;
    }
    .window-outer {
        background: #ffffff;
        border: 2px solid #8abbe0;
        border-radius: 18px;
        height: 220px;
        padding: 10px;
        display: flex;
        align-items: center;
        justify-content: center;
        box-shadow: 0 8px 22px rgba(15, 41, 66, 0.09);
        margin-bottom: 12px;
        overflow: hidden;
    }
    .window-closed {
        width: 100%;
        height: 100%;
        border-radius: 12px;
        background: linear-gradient(135deg, #1d5fa7 0%, #2563eb 100%);
        border-bottom: 7px solid #0f3d70;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        color: #ffffff !important;
        text-align: center;
        padding: 8px;
    }
    .window-handle {
        width: 48px;
        height: 6px;
        border-radius: 999px;
        background: rgba(255, 255, 255, 0.7);
        margin-bottom: 10px;
    }
    .window-label {
        font-size: 16px;
        font-weight: 700;
        color: #ffffff !important;
    }
    .window-sub {
        font-size: 12px;
        color: #e0f2fe !important;
        margin-top: 4px;
    }
    .window-open {
        width: 100%;
        height: 100%;
        border-radius: 12px;
        background: linear-gradient(135deg, #ecfdf5 0%, #dcfce7 100%);
        border: 2px solid #16a34a;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        text-align: center;
        padding: 8px;
    }
    .revealed-num {
        font-size: 72px;
        font-weight: 900;
        line-height: 1;
        color: #15803d !important;
    }
    .revealed-caption {
        font-size: 13px;
        font-weight: 700;
        color: #166534 !important;
        margin-top: 6px;
    }

    /* Force high-contrast visible text on all buttons across mobile & dark themes */
    div.stButton > button {
        background-color: #ffffff !important;
        color: #0b3c6d !important;
        border: 2px solid #7cb3dc !important;
        border-radius: 10px !important;
        font-weight: 800 !important;
        height: 46px !important;
        font-size: 16px !important;
        padding: 0px 6px !important;
        opacity: 1 !important;
    }
    div.stButton > button:hover {
        background-color: #dbeafe !important;
        color: #072849 !important;
        border-color: #2563eb !important;
    }
    div.stButton > button[kind="primary"] {
        background-color: #1d5fa7 !important;
        color: #ffffff !important;
        border: 2px solid #1d5fa7 !important;
    }
    div.stButton > button:disabled {
        background-color: #fee2e2 !important;
        color: #b91c1c !important;
        border: 2px solid #f87171 !important;
        opacity: 1 !important;
    }
</style>
""",
    unsafe_allow_html=True,
)


def play_happy_sound(trigger_id: int) -> None:
    """Play a cheerful ascending chime in the browser when a round is won."""
    if trigger_id <= 0:
        return
    components.html(
        f"""
        <script>
        (function() {{
            const AudioCtx = window.AudioContext || window.webkitAudioContext;
            if (!AudioCtx) return;
            const ctx = new AudioCtx();
            const notes = [523.25, 659.25, 783.99, 1046.50];
            notes.forEach((freq, idx) => {{
                const osc = ctx.createOscillator();
                const gain = ctx.createGain();
                osc.type = "triangle";
                osc.frequency.value = freq;
                const start = ctx.currentTime + idx * 0.11;
                const end = start + 0.22;
                gain.gain.setValueAtTime(0.001, start);
                gain.gain.exponentialRampToValueAtTime(0.18, start + 0.03);
                gain.gain.exponentialRampToValueAtTime(0.0001, end);
                osc.connect(gain);
                gain.connect(ctx.destination);
                osc.start(start);
                osc.stop(end);
            }});
        }})();
        </script>
        """,
        height=0,
    )


def pick_target() -> int:
    low, high = (0, 9) if st.session_state.range_mode == "0-9" else (10, 20)
    return random.randint(low, high)


def reset_full_game(custom_msg: str | None = None) -> None:
    st.session_state.round_number = 1
    st.session_state.score = 0
    st.session_state.target_number = pick_target()
    st.session_state.attempts_left = st.session_state.max_attempts
    st.session_state.wrong_guesses = []
    st.session_state.window_open = False
    st.session_state.round_failed = False
    st.session_state.last_won_number = None
    st.session_state.celebrate_seq = 0
    low, high = (0, 9) if st.session_state.range_mode == "0-9" else (10, 20)
    st.session_state.feedback = custom_msg or (
        f"{low} se {high} ke darmiyan number guess karen!"
    )


# Initialize state
if "max_attempts" not in st.session_state:
    st.session_state.max_attempts = 3
if "range_mode" not in st.session_state:
    st.session_state.range_mode = "0-9"
if "round_number" not in st.session_state:
    st.session_state.round_number = 1
if "score" not in st.session_state:
    st.session_state.score = 0
if "target_number" not in st.session_state:
    st.session_state.target_number = random.randint(0, 9)
if "attempts_left" not in st.session_state:
    st.session_state.attempts_left = st.session_state.max_attempts
if "wrong_guesses" not in st.session_state:
    st.session_state.wrong_guesses = []
if "window_open" not in st.session_state:
    st.session_state.window_open = False
if "round_failed" not in st.session_state:
    st.session_state.round_failed = False
if "last_won_number" not in st.session_state:
    st.session_state.last_won_number = None
if "celebrate_seq" not in st.session_state:
    st.session_state.celebrate_seq = 0
if "feedback" not in st.session_state:
    st.session_state.feedback = "0 se 9 ke darmiyan number guess karen!"


def handle_guess(num: int) -> None:
    if st.session_state.window_open and not st.session_state.round_failed:
        st.session_state.window_open = False
        st.session_state.last_won_number = None

    if st.session_state.round_failed or num in st.session_state.wrong_guesses:
        return

    if num == st.session_state.target_number:
        st.session_state.score += 1
        st.session_state.window_open = True
        st.session_state.last_won_number = num
        st.session_state.celebrate_seq += 1
        st.session_state.feedback = (
            f"Wah! Sahi number {num} tha! Window khul gayi — ab agla attempt shuru!"
        )
        st.balloons()
        play_happy_sound(st.session_state.celebrate_seq)
        st.session_state.round_number += 1
        st.session_state.target_number = pick_target()
        st.session_state.attempts_left = st.session_state.max_attempts
        st.session_state.wrong_guesses = []
    else:
        if num not in st.session_state.wrong_guesses:
            st.session_state.wrong_guesses.append(num)
        st.session_state.attempts_left -= 1
        if st.session_state.attempts_left <= 0:
            st.session_state.attempts_left = 0
            st.session_state.round_failed = True
            st.session_state.window_open = True
            st.session_state.last_won_number = st.session_state.target_number
            st.session_state.feedback = (
                f"Attempts khatam! Sahi number {st.session_state.target_number} tha."
            )
        else:
            direction = (
                "Bada (Higher)" if num < st.session_state.target_number else "Chota (Lower)"
            )
            st.session_state.feedback = (
                f"{num} par kaata (✖) lag gaya! Sahi number is se {direction} hai."
            )


# --- Header ---
st.markdown(
    """
    <div class="game-header">
        <div class="game-title">🎯 Hammad Ali Guessing Game</div>
        <div class="game-subtitle">Window ke peeche chupa number bhoojen aur phuljhadiyon ka maza len!</div>
    </div>
    """,
    unsafe_allow_html=True,
)

# --- Top Controls: Attempts & Range ---
ctrl_left, ctrl_right = st.columns(2)

with ctrl_left:
    st.markdown('<div class="control-card">', unsafe_allow_html=True)
    st.write(f"**Attempts: {st.session_state.max_attempts}**")
    c_dec, c_inc = st.columns(2)
    with c_dec:
        if st.button("➖", key="att_dec", use_container_width=True):
            if st.session_state.max_attempts > 1:
                st.session_state.max_attempts -= 1
                reset_full_game(
                    f"Attempts {st.session_state.max_attempts} kar diye gaye. Naya game shuru!"
                )
                st.rerun()
    with c_inc:
        if st.button("➕", key="att_inc", use_container_width=True):
            if st.session_state.max_attempts < 10:
                st.session_state.max_attempts += 1
                reset_full_game(
                    f"Attempts {st.session_state.max_attempts} kar diye gaye. Naya game shuru!"
                )
                st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

with ctrl_right:
    st.markdown('<div class="control-card">', unsafe_allow_html=True)
    st.write(f"**Range: {st.session_state.range_mode}**")
    r_col1, r_col2 = st.columns(2)
    with r_col1:
        if st.button(
            "0-9",
            key="range_0_9",
            type="primary" if st.session_state.range_mode == "0-9" else "secondary",
            use_container_width=True,
        ):
            st.session_state.range_mode = "0-9"
            reset_full_game("Range 0 se 9 set ho gayi. Naya game shuru!")
            st.rerun()
    with r_col2:
        if st.button(
            "10-20",
            key="range_10_20",
            type="primary" if st.session_state.range_mode == "10-20" else "secondary",
            use_container_width=True,
        ):
            st.session_state.range_mode = "10-20"
            reset_full_game("Range 10 se 20 set ho gayi. Naya game shuru!")
            st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

# --- Status Strip ---
st.info(
    f"**Score:** {st.session_state.score} | "
    f"**Round:** {st.session_state.round_number} | "
    f"**Baaqi:** {st.session_state.attempts_left}\n\n"
    f"{st.session_state.feedback}"
)

# --- Main Area: Number Boxes (Left) & Mystery Window (Right) ---
boxes_col, window_col = st.columns([1.2, 1.2])

with boxes_col:
    st.markdown("**🔢 Guess Boxes**")
    numbers = (
        list(range(0, 10))
        if st.session_state.range_mode == "0-9"
        else list(range(10, 21))
    )
    grid = st.columns(3)
    for idx, num in enumerate(numbers):
        with grid[idx % 3]:
            is_wrong = num in st.session_state.wrong_guesses
            label = f"✖ {num}" if is_wrong else f"{num}"
            if st.button(
                label,
                key=f"guess_box_{st.session_state.round_number}_{st.session_state.range_mode}_{num}",
                disabled=is_wrong or st.session_state.round_failed,
                use_container_width=True,
            ):
                handle_guess(num)
                st.rerun()

with window_col:
    st.markdown("**🪟 Guess Window**")
    if st.session_state.window_open and st.session_state.last_won_number is not None:
        caption = (
            "Sahi Guess! Agla attempt tayar hai"
            if not st.session_state.round_failed
            else "Sahi Number"
        )
        window_html = f"""
        <div class="window-outer">
            <div class="window-open">
                <div class="revealed-num">{st.session_state.last_won_number}</div>
                <div class="revealed-caption">{caption}</div>
            </div>
        </div>
        """
    else:
        window_html = """
        <div class="window-outer">
            <div class="window-closed">
                <div class="window-handle"></div>
                <div class="window-label">Window Band Hai</div>
                <div class="window-sub">Sahi number dabane par khulegi</div>
            </div>
        </div>
        """

    st.markdown(window_html, unsafe_allow_html=True)

    btn_label = (
        "▶️ Window Band Karen"
        if st.session_state.window_open and not st.session_state.round_failed
        else "🔄 Naya Game"
    )
    if st.button(btn_label, key="action_btn", type="primary", use_container_width=True):
        if st.session_state.window_open and not st.session_state.round_failed:
            st.session_state.window_open = False
            st.session_state.last_won_number = None
            st.session_state.feedback = (
                f"Round {st.session_state.round_number} chal raha hai! Number guess karen."
            )
        else:
            reset_full_game()
        st.rerun()
