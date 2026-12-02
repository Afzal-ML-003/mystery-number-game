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
        background:
            radial-gradient(circle at 15% 10%, rgba(255, 255, 255, 0.55) 0%, transparent 38%),
            linear-gradient(125deg, rgba(255, 255, 255, 0.40) 0%, rgba(255, 255, 255, 0.05) 35%, rgba(14, 116, 144, 0.14) 70%, rgba(255, 255, 255, 0.35) 100%),
            linear-gradient(160deg, #bae6fd 0%, #7dd3fc 42%, #38bdf8 78%, #7dd3fc 100%);
        color: #082f49;
    }
    .block-container {
        padding-top: 1.2rem;
        padding-bottom: 2rem;
        max-width: 720px;
    }
    .game-header {
        background: linear-gradient(145deg, rgba(255, 255, 255, 0.96), rgba(224, 242, 254, 0.90));
        border: 1px solid rgba(255, 255, 255, 0.9);
        border-radius: 18px;
        padding: 16px 18px;
        margin-bottom: 12px;
        box-shadow: 0 10px 24px rgba(3, 105, 161, 0.16), inset 0 1px 1px rgba(255, 255, 255, 0.95);
    }
    .game-title {
        font-size: 25px;
        font-weight: 800;
        color: #0c4a6e;
        margin: 0;
        line-height: 1.2;
        letter-spacing: -0.2px;
    }
    .game-subtitle {
        font-size: 13px;
        color: #0369a1;
        margin-top: 5px;
        font-weight: 500;
    }
    .stats-bar {
        display: grid;
        grid-template-columns: repeat(4, 1fr);
        gap: 8px;
        margin-bottom: 12px;
    }
    .stat-box {
        background: linear-gradient(145deg, rgba(255, 255, 255, 0.94), rgba(240, 249, 255, 0.86));
        border: 1px solid rgba(255, 255, 255, 0.9);
        border-radius: 14px;
        padding: 10px 8px;
        text-align: center;
        box-shadow: 0 4px 12px rgba(3, 105, 161, 0.10);
    }
    .stat-label {
        font-size: 11px;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        color: #0284c7;
    }
    .stat-value {
        font-size: 19px;
        font-weight: 800;
        color: #0c4a6e;
        margin-top: 2px;
    }
    .feedback-banner {
        background: linear-gradient(145deg, rgba(255, 255, 255, 0.95), rgba(224, 242, 254, 0.88));
        border-left: 5px solid #0284c7;
        border-radius: 12px;
        padding: 11px 14px;
        margin-bottom: 14px;
        font-size: 14px;
        font-weight: 600;
        color: #082f49;
        box-shadow: 0 4px 12px rgba(3, 105, 161, 0.10);
    }
    .control-card {
        background: linear-gradient(145deg, rgba(255, 255, 255, 0.93), rgba(224, 242, 254, 0.86));
        border: 1px solid rgba(255, 255, 255, 0.88);
        border-radius: 14px;
        padding: 10px 12px;
        box-shadow: 0 5px 14px rgba(3, 105, 161, 0.12), inset 0 1px 1px rgba(255, 255, 255, 0.9);
        margin-bottom: 10px;
    }
    .panel-title {
        font-size: 14px;
        font-weight: 800;
        color: #0c4a6e;
        margin-bottom: 8px;
    }
    .window-outer {
        background: linear-gradient(145deg, #f0f9ff, #bae6fd);
        border: 2px solid #ffffff;
        border-radius: 18px;
        height: 224px;
        padding: 10px;
        display: flex;
        align-items: center;
        justify-content: center;
        box-shadow: 0 10px 24px rgba(3, 105, 161, 0.22), inset 0 1px 2px rgba(255, 255, 255, 0.95);
        margin-bottom: 12px;
        overflow: hidden;
    }
    .window-closed {
        width: 100%;
        height: 100%;
        border-radius: 12px;
        background: linear-gradient(145deg, #0284c7 0%, #0369a1 55%, #0ea5e9 100%);
        border-bottom: 7px solid #0c4a6e;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        color: #ffffff !important;
        text-align: center;
        padding: 8px;
        box-shadow: inset 0 2px 6px rgba(255, 255, 255, 0.35);
    }
    .window-handle {
        width: 52px;
        height: 6px;
        border-radius: 999px;
        background: rgba(255, 255, 255, 0.8);
        margin-bottom: 10px;
    }
    .window-label {
        font-size: 16px;
        font-weight: 800;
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
        background: linear-gradient(135deg, #ecfdf5 0%, #bbf7d0 100%);
        border: 2px solid #16a34a;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        text-align: center;
        padding: 8px;
        animation: popReveal 0.32s ease-out;
    }
    @keyframes popReveal {
        0% { transform: scale(0.88); opacity: 0.5; }
        100% { transform: scale(1); opacity: 1; }
    }
    .revealed-num {
        font-size: 74px;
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
    .game-footer {
        text-align: center;
        font-size: 12px;
        color: #0c4a6e;
        opacity: 0.82;
        margin-top: 18px;
        padding-top: 8px;
    }

    div.stButton > button {
        background: linear-gradient(180deg, #ffffff 0%, #e0f2fe 100%) !important;
        color: #0c4a6e !important;
        border: 2px solid #38bdf8 !important;
        border-radius: 10px !important;
        font-weight: 800 !important;
        height: 46px !important;
        font-size: 16px !important;
        padding: 0px 6px !important;
        opacity: 1 !important;
        box-shadow: 0 3px 8px rgba(2, 132, 199, 0.16), inset 0 1px 1px #ffffff !important;
        transition: transform 0.1s ease, background 0.15s ease !important;
    }
    div.stButton > button:hover {
        background: linear-gradient(180deg, #e0f2fe 0%, #bae6fd 100%) !important;
        color: #082f49 !important;
        border-color: #0284c7 !important;
        transform: translateY(-1px);
    }
    div.stButton > button[kind="primary"] {
        background: linear-gradient(180deg, #0ea5e9 0%, #0369a1 100%) !important;
        color: #ffffff !important;
        border: 2px solid #0284c7 !important;
    }
    div.stButton > button:disabled {
        background: linear-gradient(180deg, #fee2e2 0%, #fecaca 100%) !important;
        color: #b91c1c !important;
        border: 2px solid #f87171 !important;
        opacity: 1 !important;
        box-shadow: none !important;
        transform: none !important;
    }
</style>
""",
    unsafe_allow_html=True,
)


def play_sound_event(sound_type: str | None, trigger_id: int, muted: bool) -> None:
    """Play tick, bad, or happy sound effects in the browser unless muted."""
    if muted or not sound_type or trigger_id <= 0:
        return

    if sound_type == "tick":
        js_body = """
            const osc = ctx.createOscillator();
            const gain = ctx.createGain();
            osc.type = "sine";
            osc.frequency.setValueAtTime(920, ctx.currentTime);
            osc.frequency.exponentialRampToValueAtTime(520, ctx.currentTime + 0.045);
            gain.gain.setValueAtTime(0.001, ctx.currentTime);
            gain.gain.exponentialRampToValueAtTime(0.16, ctx.currentTime + 0.006);
            gain.gain.exponentialRampToValueAtTime(0.0001, ctx.currentTime + 0.05);
            osc.connect(gain);
            gain.connect(ctx.destination);
            osc.start(ctx.currentTime);
            osc.stop(ctx.currentTime + 0.055);
        """
    elif sound_type == "bad":
        js_body = """
            const notes = [311.13, 233.08];
            notes.forEach((freq, idx) => {
                const osc = ctx.createOscillator();
                const gain = ctx.createGain();
                osc.type = "sawtooth";
                osc.frequency.value = freq;
                const start = ctx.currentTime + idx * 0.14;
                const end = start + 0.18;
                gain.gain.setValueAtTime(0.001, start);
                gain.gain.exponentialRampToValueAtTime(0.14, start + 0.02);
                gain.gain.exponentialRampToValueAtTime(0.0001, end);
                osc.connect(gain);
                gain.connect(ctx.destination);
                osc.start(start);
                osc.stop(end);
            });
        """
    elif sound_type == "happy":
        js_body = """
            const notes = [523.25, 659.25, 783.99, 1046.50];
            notes.forEach((freq, idx) => {
                const osc = ctx.createOscillator();
                const gain = ctx.createGain();
                osc.type = "triangle";
                osc.frequency.value = freq;
                const start = ctx.currentTime + idx * 0.11;
                const end = start + 0.24;
                gain.gain.setValueAtTime(0.001, start);
                gain.gain.exponentialRampToValueAtTime(0.20, start + 0.03);
                gain.gain.exponentialRampToValueAtTime(0.0001, end);
                osc.connect(gain);
                gain.connect(ctx.destination);
                osc.start(start);
                osc.stop(end);
            });
        """
    else:
        return

    components.html(
        f"""
        <script>
        (function() {{
            // trigger: {trigger_id}
            const AudioCtx = window.AudioContext || window.webkitAudioContext;
            if (!AudioCtx) return;
            const ctx = new AudioCtx();
            if (ctx.state === "suspended") {{
                ctx.resume();
            }}
            {js_body}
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
    st.session_state.streak = 0
    st.session_state.target_number = pick_target()
    st.session_state.attempts_left = st.session_state.max_attempts
    st.session_state.wrong_guesses = []
    st.session_state.window_open = False
    st.session_state.round_failed = False
    st.session_state.last_won_number = None
    st.session_state.last_sound = None
    st.session_state.sound_seq = 0
    st.session_state.show_balloons = False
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
if "best_score" not in st.session_state:
    st.session_state.best_score = 0
if "streak" not in st.session_state:
    st.session_state.streak = 0
if "muted" not in st.session_state:
    st.session_state.muted = False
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
if "last_sound" not in st.session_state:
    st.session_state.last_sound = None
if "sound_seq" not in st.session_state:
    st.session_state.sound_seq = 0
if "show_balloons" not in st.session_state:
    st.session_state.show_balloons = False
if "feedback" not in st.session_state:
    st.session_state.feedback = "0 se 9 ke darmiyan number guess karen!"


def trigger_sound(kind: str) -> None:
    st.session_state.last_sound = kind
    st.session_state.sound_seq += 1


def handle_guess(num: int) -> None:
    if st.session_state.window_open and not st.session_state.round_failed:
        st.session_state.window_open = False
        st.session_state.last_won_number = None

    if st.session_state.round_failed or num in st.session_state.wrong_guesses:
        return

    trigger_sound("tick")

    if num == st.session_state.target_number:
        st.session_state.streak += 1
        bonus = 1 if st.session_state.streak >= 3 else 0
        st.session_state.score += 1 + bonus
        if st.session_state.score > st.session_state.best_score:
            st.session_state.best_score = st.session_state.score
        st.session_state.window_open = True
        st.session_state.last_won_number = num
        st.session_state.show_balloons = True
        trigger_sound("happy")
        bonus_note = " (+1 Streak Bonus!)" if bonus else ""
        st.session_state.feedback = (
            f"Shabash! Sahi number {num} tha{bonus_note}! Window khul gayi — ab agla round shuru!"
        )
        st.session_state.round_number += 1
        st.session_state.target_number = pick_target()
        st.session_state.attempts_left = st.session_state.max_attempts
        st.session_state.wrong_guesses = []
    else:
        if num not in st.session_state.wrong_guesses:
            st.session_state.wrong_guesses.append(num)
        st.session_state.attempts_left -= 1
        st.session_state.streak = 0
        trigger_sound("bad")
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


if st.session_state.show_balloons:
    st.balloons()
    st.session_state.show_balloons = False

play_sound_event(st.session_state.last_sound, st.session_state.sound_seq, st.session_state.muted)

# --- Header + Sound Toggle ---
hdr_col, mute_col = st.columns([4.2, 1.3])
with hdr_col:
    st.markdown(
        """
        <div class="game-header">
            <div class="game-title">🎯 Hammad Ali Guessing Game</div>
            <div class="game-subtitle">Band window ke peeche chupa number bhoojen aur balloons ka maza len!</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
with mute_col:
    st.write("")
    mute_label = "🔇 Mute" if not st.session_state.muted else "🔊 Sound"
    if st.button(mute_label, key="mute_btn", use_container_width=True):
        st.session_state.muted = not st.session_state.muted
        if not st.session_state.muted:
            trigger_sound("tick")
        st.rerun()

# --- Stats Strip ---
st.markdown(
    f"""
    <div class="stats-bar">
        <div class="stat-box">
            <div class="stat-label">Score</div>
            <div class="stat-value">{st.session_state.score}</div>
        </div>
        <div class="stat-box">
            <div class="stat-label">Best</div>
            <div class="stat-value">{st.session_state.best_score}</div>
        </div>
        <div class="stat-box">
            <div class="stat-label">Streak</div>
            <div class="stat-value">{st.session_state.streak}🔥</div>
        </div>
        <div class="stat-box">
            <div class="stat-label">Attempts</div>
            <div class="stat-value">{st.session_state.attempts_left}/{st.session_state.max_attempts}</div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# --- Feedback Banner ---
st.markdown(
    f'<div class="feedback-banner">💬 {st.session_state.feedback}</div>',
    unsafe_allow_html=True,
)

# --- Controls: Attempts & Range ---
ctrl_left, ctrl_right = st.columns(2)

with ctrl_left:
    st.markdown('<div class="control-card">', unsafe_allow_html=True)
    st.markdown(
        f'<div class="panel-title">🎯 Attempts Limit: {st.session_state.max_attempts}</div>',
        unsafe_allow_html=True,
    )
    c_dec, c_inc = st.columns(2)
    with c_dec:
        if st.button("➖ Kam", key="att_dec", use_container_width=True):
            trigger_sound("tick")
            if st.session_state.max_attempts > 1:
                st.session_state.max_attempts -= 1
                reset_full_game(
                    f"Attempts {st.session_state.max_attempts} kar diye gaye. Naya game shuru!"
                )
                st.rerun()
    with c_inc:
        if st.button("➕ Zyada", key="att_inc", use_container_width=True):
            trigger_sound("tick")
            if st.session_state.max_attempts < 10:
                st.session_state.max_attempts += 1
                reset_full_game(
                    f"Attempts {st.session_state.max_attempts} kar diye gaye. Naya game shuru!"
                )
                st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

with ctrl_right:
    st.markdown('<div class="control-card">', unsafe_allow_html=True)
    st.markdown(
        f'<div class="panel-title">🔢 Number Range: {st.session_state.range_mode}</div>',
        unsafe_allow_html=True,
    )
    r_col1, r_col2 = st.columns(2)
    with r_col1:
        if st.button(
            "0 - 9",
            key="range_0_9",
            type="primary" if st.session_state.range_mode == "0-9" else "secondary",
            use_container_width=True,
        ):
            trigger_sound("tick")
            st.session_state.range_mode = "0-9"
            reset_full_game("Range 0 se 9 set ho gayi. Naya game shuru!")
            st.rerun()
    with r_col2:
        if st.button(
            "10 - 20",
            key="range_10_20",
            type="primary" if st.session_state.range_mode == "10-20" else "secondary",
            use_container_width=True,
        ):
            trigger_sound("tick")
            st.session_state.range_mode = "10-20"
            reset_full_game("Range 10 se 20 set ho gayi. Naya game shuru!")
            st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

# --- Main Game Area ---
boxes_col, window_col = st.columns([1.2, 1.2])

with boxes_col:
    st.markdown(
        f'<div class="panel-title">🔢 Guess Boxes (Round {st.session_state.round_number})</div>',
        unsafe_allow_html=True,
    )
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
    st.markdown('<div class="panel-title">🪟 Mystery Window</div>', unsafe_allow_html=True)
    if st.session_state.window_open and st.session_state.last_won_number is not None:
        caption = (
            "Sahi Guess! Agla round tayar hai"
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
        trigger_sound("tick")
        if st.session_state.window_open and not st.session_state.round_failed:
            st.session_state.window_open = False
            st.session_state.last_won_number = None
            st.session_state.feedback = (
                f"Round {st.session_state.round_number} chal raha hai! Number guess karen."
            )
        else:
            reset_full_game()
        st.rerun()

st.markdown(
    '<div class="game-footer">Hammad Ali Guessing Game • Built with Streamlit</div>',
    unsafe_allow_html=True,
)
