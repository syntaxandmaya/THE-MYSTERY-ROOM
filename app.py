
import streamlit as st

st.set_page_config(
    page_title="The Mystery Room",
    page_icon="🔎",
    layout="centered"
)

# SESSION STATE
if "submitted" not in st.session_state:
    st.session_state.submitted = False

# TITLE
st.title("🔎 THE MYSTERY ROOM")
st.subheader("CASE 001: MISSING PHONE")

st.markdown("---")

st.markdown("### WELCOME, DETECTIVE!")
st.write("Zaynn's phone went missing during lunch break.")
st.write("Three students were present near the classroom.")
st.write("Your mission is to solve the mystery!")

# CASE STORY
with st.expander("📁 CASE STORY", expanded=True):
    st.write("Zaynn left his phone on his classroom desk before going to the canteen at 1:00 PM.")
    st.write("When he returned at 1:30 PM, his phone was missing.")

# SUSPECTS
st.markdown("### 🕵️ SUSPECTS")

suspects = {
    "ZARA": "I was reading a book in the library.",
    "AARON": "I was playing in the playground.",
    "INAYAT": "I borrowed Zaynn's notebook and returned it to his desk."
}

for name, statement in suspects.items():
    with st.expander(name):
        st.write(statement)

# EVIDENCE
st.markdown("### 🔍 EVIDENCE ROOM")

clues = [
    ("CLUE 1", "Zaynn's notebook was found on his desk."),
    ("CLUE 2", "A classroom camera showed Inayat returning the notebook at 1:20 PM."),
    ("CLUE 3", "Zaynn received a message at 1:25 PM: 'I have your phone. You left it in the library.'"),
    ("CLUE 4", "Zaynn checked the library and found his phone.")
]

for title, clue in clues:
    st.info(f"**{title}**\n\n{clue}")

st.markdown("---")

# DETECTIVE QUIZ
st.markdown("## 📝 DETECTIVE QUIZ")
st.write("Answer all four questions to complete the investigation.")

with st.form("detective_quiz"):

    q1 = st.radio(
        "Q1. Where did Zaynn leave his phone?",
        ["A. Classroom", "B. Canteen", "C. Library"]
    )

    q2 = st.radio(
        "Q2. Who returned Zaynn's notebook?",
        ["A. Zara", "B. Aaron", "C. Inayat"]
    )

    q3 = st.radio(
        "Q3. What did the message say?",
        [
            "A. The phone was stolen.",
            "B. The phone was in the library.",
            "C. The phone was in the canteen."
        ]
    )

    q4 = st.radio(
        "Q4. Was Zaynn's phone actually stolen?",
        ["A. Yes", "B. No"]
    )

    submitted = st.form_submit_button("🔎 SOLVE THE CASE")

    if submitted:
        answers = [q1[0], q2[0], q3[0], q4[0]]
        correct_answers = ["A", "C", "B", "B"]

        score = sum(
            10 for a, c in zip(answers, correct_answers)
            if a == c
        )

        st.session_state.score = score
        st.session_state.submitted = True

# FINAL REPORT
if st.session_state.submitted:

    score = st.session_state.score

    st.markdown("---")
    st.markdown("## 📋 CASE REPORT")

    st.success("Investigation completed!")

    st.metric("YOUR SCORE", f"{score} / 40")

    if score == 40:
        rank = "🏆 MASTER DETECTIVE!"
    elif score >= 20:
        rank = "🥇 JUNIOR DETECTIVE!"
    elif score >= 10:
        rank = "🔎 DETECTIVE IN TRAINING!"
    else:
        rank = "📚 ROOKIE DETECTIVE!"

    st.subheader(f"Rank: {rank}")

    st.balloons()

    st.success(
        "CASE SOLVED! Zaynn's phone was found in the library."
    )

    if st.button("🔄 RESTART INVESTIGATION"):
        st.session_state.submitted = False
        st.rerun()

st.markdown("---")
st.caption("THE MYSTERY ROOM | CASE 001")
st.caption("Thank you for playing, Detective!")
