
import streamlit as st
import random

# پیج کی بنیادی سیٹنگز
st.set_page_config(page_title="Mystery Number Guess", page_icon="🎯", layout="centered")

# کسٹم CSS (ڈیزائن اور Fade ایفیکٹ کے لیے)
st.markdown("""
<style>
    .mystery-box {
        background: linear-gradient(135deg, #1e1e2f 0%, #2a2a40 100%);
        border: 3px dashed #6c5ce7;
        border-radius: 20px;
        height: 240px;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        box-shadow: 0 10px 25px rgba(0,0,0,0.3);
        margin-bottom: 15px;
    }
    .faded-number {
        font-size: 95px;
        font-weight: 900;
        color: rgba(255, 255, 255, 0.08);
        filter: blur(8px);
        user-select: none;
        transition: all 0.5s ease;
    }
    .revealed-number {
        font-size: 95px;
        font-weight: 900;
        color: #00cec9;
        text-shadow: 0 0 20px rgba(0, 206, 201, 0.6);
        filter: blur(0px);
        transition: all 0.5s ease;
    }
    .hint-text {
        color: #a29bfe;
        font-size: 16px;
        margin-top: 5px;
    }
    .stButton>button {
        border-radius: 10px;
        font-weight: bold;
        height: 48px;
        font-size: 18px;
    }
</style>
""", unsafe_allow_html=True)

# گیم اسٹیٹ شروع کرنا
if "max_attempts" not in st.session_state:
    st.session_state.max_attempts = 3
if "range_mode" not in st.session_state:
    st.session_state.range_mode = "0-9"  # یا "10-20"
if "target_number" not in st.session_state:
    st.session_state.target_number = random.randint(0, 9)
if "attempts_left" not in st.session_state:
    st.session_state.attempts_left = st.session_state.max_attempts
if "guessed_numbers" not in st.session_state:
    st.session_state.guessed_numbers = []
if "game_over" not in st.session_state:
    st.session_state.game_over = False
if "won" not in st.session_state:
    st.session_state.won = False
if "feedback" not in st.session_state:
    st.session_state.feedback = "Ek number chunen aur khel shuru karen!"

def start_new_game():
    low, high = (0, 9) if st.session_state.range_mode == "0-9" else (10, 20)
    st.session_state.target_number = random.randint(low, high)
    st.session_state.attempts_left = st.session_state.max_attempts
    st.session_state.guessed_numbers = []
    st.session_state.game_over = False
    st.session_state.won = False
    st.session_state.feedback = f"Naya game! {low} se {high} ke darmiyan number guess karen."

def make_guess(num):
    if st.session_state.game_over or num in st.session_state.guessed_numbers:
        return
    
    st.session_state.guessed_numbers.append(num)
    
    if num == st.session_state.target_number:
        st.session_state.won = True
        st.session_state.game_over = True
        st.session_state.feedback = f"🎉 Zabardast! Sahi jawab {num} hi tha!"
    else:
        st.session_state.attempts_left -= 1
        if st.session_state.attempts_left <= 0:
            st.session_state.game_over = True
            st.session_state.feedback = f"😢 Game Over! Sahi number {st.session_state.target_number} tha."
        else:
            hint = "Bada (Higher) ⬆️" if num < st.session_state.target_number else "Chota (Lower) ⬇️"
            st.session_state.feedback = f"❌ Galat! {num} se {hint} number try karen."

# --- ہیڈر ---
st.title("🎯 Mystery Number Guess")

# --- اوپر والے کنٹرولز (Attempts اور Range) ---
st.markdown("### ⚙️ Game Controls")
ctrl_col1, ctrl_col2 = st.columns(2)

with ctrl_col1:
    st.write(f"**Attempts (Moqay): {st.session_state.max_attempts}**")
    b_minus, b_plus = st.columns(2)
    with b_minus:
        if st.button("➖ Kam", use_container_width=True):
            if st.session_state.max_attempts > 1:
                st.session_state.max_attempts -= 1
                start_new_game()
                st.rerun()
    with b_plus:
        if st.button("➕ Zyada", use_container_width=True):
            if st.session_state.max_attempts < 10:
                st.session_state.max_attempts += 1
                start_new_game()
                st.rerun()

with ctrl_col2:
    st.write(f"**Range: {st.session_state.range_mode}**")
    r_0_9, r_10_20 = st.columns(2)
    with r_0_9:
        if st.button("0 se 9", type="primary" if st.session_state.range_mode == "0-9" else "secondary", use_container_width=True):
            st.session_state.range_mode = "0-9"
            start_new_game()
            st.rerun()
    with r_10_20:
        if st.button("10 se 20", type="primary" if st.session_state.range_mode == "10-20" else "secondary", use_container_width=True):
            st.session_state.range_mode = "10-20"
            start_new_game()
            st.rerun()

st.divider()

# --- اسٹیٹس بار ---
st.info(f"**Baaqi Attempts:** {'❤️ ' * st.session_state.attempts_left} ({st.session_state.attempts_left})  |  **Status:** {st.session_state.feedback}")

# --- مین گیم ایریا (ایک طرف نمبرز، دوسری طرف بڑا Fade Box) ---
left_col, right_col = st.columns([1.2, 1.5])

# بائیں طرف: نمبرز کے بٹن
with left_col:
    st.markdown("#### 🔢 Number Chunen")
    numbers = list(range(0, 10)) if st.session_state.range_mode == "0-9" else list(range(10, 21))
    
    # نمبرز کو 2 یا 3 کالمز کی گرڈ میں دکھانا تاکہ موبائل پر آسانی سے دبائے جا سکیں
    cols = st.columns(3)
    for idx, num in enumerate(numbers):
        with cols[idx % 3]:
            is_used = num in st.session_state.guessed_numbers
            btn_label = f"❌ {num}" if (is_used and num != st.session_state.target_number) else (f"✅ {num}" if is_used else f"{num}")
            if st.button(
                btn_label,
                key=f"num_{num}",
                disabled=is_used or st.session_state.game_over,
                use_container_width=True
            ):
                make_guess(num)
                st.rerun()

# دائیں طرف: بڑا Mystery Fade Box
with right_col:
    st.markdown("#### 🔮 Mystery Box")
    num_class = "revealed-number" if st.session_state.game_over else "faded-number"
    sub_text = "Jawab Zahir Ho Gaya!" if st.session_state.game_over else "Dhundla Number Pehchanen..."
    
    st.markdown(f"""
    <div class="mystery-box">
        <div class="{num_class}">{st.session_state.target_number}</div>
        <div class="hint-text">{sub_text}</div>
    </div>
    """, unsafe_allow_html=True)
    
    if st.button("🔄 Naya Game Khelen", type="primary", use_container_width=True):
        start_new_game()
        st.rerun()
