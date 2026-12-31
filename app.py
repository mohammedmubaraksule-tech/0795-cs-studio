import streamlit as st
import json
import random
import os

# 1. Page Configuration
st.set_page_config(
    page_title="0795 CS Studio • Mubarak Sule Mohammed",
    page_icon="icon.jpg",
    layout="centered"
)

# 2. EdTech Design System (Duolingo + Coursera Inspired)
st.markdown("""
<style>
    @import url('https://googleapis.com');

    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', sans-serif;
    }

    .block-container {
        padding-top: 1.5rem;
        padding-bottom: 4rem;
        max-width: 800px;
    }
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}

    .brand-navbar {
        display: flex;
        align-items: center;
        justify-content: space-between;
        padding: 0.7rem 1.15rem;
        background: #ffffff;
        border: 2px solid #e5e7eb;
        border-radius: 16px;
        margin-bottom: 1.1rem;
    }
    .brand-left {
        display: flex;
        align-items: center;
        gap: 0.8rem;
    }
    .brand-logo {
        background: linear-gradient(135deg, #0056D2 0%, #2563eb 100%);
        color: #ffffff;
        font-weight: 800;
        font-size: 0.88rem;
        width: 42px;
        height: 42px;
        border-radius: 11px;
        display: flex;
        align-items: center;
        justify-content: center;
        box-shadow: 0 3px 0 #003c94;
    }
    .brand-title {
        font-weight: 800;
        font-size: 1.05rem;
        color: #0f172a;
        line-height: 1.15;
    }
    .brand-sub {
        font-size: 0.78rem;
        font-weight: 600;
        color: #64748b;
    }
    .brand-pill {
        background: #eff6ff;
        color: #0056D2;
        border: 1.5px solid #bfdbfe;
        padding: 0.3rem 0.8rem;
        border-radius: 999px;
        font-size: 0.78rem;
        font-weight: 700;
    }

    .hero-banner {
        background: linear-gradient(135deg, #0f172a 0%, #0056D2 100%);
        color: #ffffff;
        padding: 1.8rem 2rem;
        border-radius: 20px;
        margin-bottom: 1.4rem;
        box-shadow: 0 12px 28px -8px rgba(0, 86, 210, 0.35);
    }
    .hero-tag {
        display: inline-block;
        background: rgba(255, 255, 255, 0.16);
        color: #e0f2fe;
        font-size: 0.74rem;
        font-weight: 700;
        padding: 0.25rem 0.75rem;
        border-radius: 999px;
        text-transform: uppercase;
        margin-bottom: 0.65rem;
    }
    .hero-banner h1 {
        margin: 0;
        font-size: 1.7rem;
        font-weight: 800;
        color: #ffffff;
    }
    .hero-banner p {
        margin: 0.45rem 0 0 0;
        font-size: 0.95rem;
        color: #dbeafe;
    }

    [data-testid="stVerticalBlockBorderWrapper"] {
        border-radius: 18px !important;
        border: 2px solid #e5e7eb !important;
        border-bottom: 4px solid #d1d5db !important;
        padding: 0.8rem 1.05rem !important;
        margin-bottom: 1.15rem !important;
        background-color: #ffffff !important;
    }

    div[role="radiogroup"] {
        gap: 0.5rem;
    }
    div[role="radiogroup"] > label {
        border: 2px solid #e5e7eb;
        border-bottom: 3px solid #d1d5db;
        border-radius: 12px;
        padding: 0.65rem 0.9rem !important;
        background: #ffffff;
        transition: all 0.12s ease;
    }
    div[role="radiogroup"] > label:hover {
        border-color: #93c5fd;
        background-color: #f8fafc;
    }

    div.stButton > button[kind="primary"] {
        background-color: #58CC02 !important;
        color: #ffffff !important;
        border: none !important;
        border-bottom: 4px solid #46a302 !important;
        border-radius: 14px !important;
        padding: 0.75rem 1.5rem !important;
        font-weight: 800 !important;
        font-size: 1.05rem !important;
        text-transform: uppercase !important;
        width: 100%;
    }
    div.stButton > button[kind="primary"]:hover {
        background-color: #61e002 !important;
    }

    div.stButton > button[kind="secondary"] {
        border: 2px solid #e5e7eb !important;
        border-bottom: 3px solid #d1d5db !important;
        border-radius: 12px !important;
        font-weight: 700 !important;
        color: #0f172a !important;
    }
</style>
""", unsafe_allow_html=True)


# 3. Load & Normalize Question Bank
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "gce_questions.json")


@st.cache_data
def load_questions():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)
    for q in data:
        q["topic"] = q.get("topic", "General Computing").strip().title()
        src = q.get("source", "GCE").upper()
        if any(tag in src for tag in ["PREDICTED", "REVISION", "CUSTOM"]):
            q["clean_source"] = "Revision Set"
        elif any(tag in src for tag in ["MOCK", "SOREMEX", "REGIONAL", "NW", "SW"]):
            q["clean_source"] = "Regional Mock"
        else:
            q["clean_source"] = "GCE"
    return data


questions = load_questions()

# 4. Personal Brand Navbar & Hero Banner
st.markdown(f"""
<div class="brand-navbar">
    <div class="brand-left">
        <div class="brand-logo">MSM</div>
        <div>
            <div class="brand-title">0795 CS Studio</div>
            <div class="brand-sub">Curated by Mubarak Sule Mohammed</div>
        </div>
    </div>
    <div class="brand-pill">⚡ {len(questions):,} Questions</div>
</div>

<div class="hero-banner">
    <div class="hero-tag">GCE A-Level Computer Science (0795)</div>
    <h1>Master Paper 1, One Topic at a Time</h1>
    <p>Mixed Past GCE (2015–2026), Regional Mocks & High-Yield Revision Sets</p>
</div>
""", unsafe_allow_html=True)

if not questions:
    st.error("⚠️ `gce_questions.json` not found in the app folder.")
    st.stop()

# 5. Top Practice Control Bar
topics = ["All Topics (Mixed)"] + \
    sorted(list(set(q["topic"] for q in questions)))
col1, col2, col3 = st.columns([2.2, 1.3, 1.2], vertical_alignment="bottom")

with col1:
    selected_topic = st.selectbox("1. Select Syllabus Topic", topics)

if selected_topic == "All Topics (Mixed)":
    topic_pool = questions
else:
    topic_pool = [q for q in questions if q["topic"] == selected_topic]

max_available = len(topic_pool)
max_selectable = min(50, max_available)
default_count = min(15, max_selectable)

with col2:
    num_questions = st.number_input(
        f"2. Question Count (Max {max_selectable})",
        min_value=1,
        max_value=max_selectable,
        value=default_count,
        step=5
    )

with col2:
    num_questions = st.number_input(
        f"2. Question Count (Max {max_available})",
        min_value=1,
        max_value=max_available,
        value=default_count,
        step=5
    )

with col3:
    reshuffle_clicked = st.button("🔀 New Mix", use_container_width=True)

# 6. Session State Management
current_config = (selected_topic, num_questions)
if (
    "quiz_set" not in st.session_state
    or st.session_state.get("quiz_config") != current_config
    or reshuffle_clicked
):
    st.session_state.quiz_config = current_config
    st.session_state.quiz_set = random.sample(topic_pool, num_questions)
    st.session_state.submitted = False

quiz_questions = st.session_state.quiz_set

# 7. Render Question Cards
user_answers = {}

for i, q in enumerate(quiz_questions):
    if q["clean_source"] == "Revision Set":
        badge_text = ":green-background[Revision Set • 0795]"
    elif q["clean_source"] == "Regional Mock":
        badge_text = f":orange-background[Regional Mock • {q['year']}]"
    else:
        badge_text = f":blue-background[GCE • {q['year']}]"

    with st.container(border=True):
        c_left, c_right = st.columns([3, 1])
        c_left.markdown(f"**Question {i + 1} of {len(quiz_questions)}**")
        c_right.markdown(badge_text)

        st.markdown(f"##### {q['question']}")

        if q.get("image"):
            img_path = os.path.join(BASE_DIR, q["image"])
            if os.path.exists(img_path):
                st.image(img_path, width=380)
        elif q.get("has_diagram"):
            st.caption(
                "📐 *Diagram question — refer to original exam paper figure if needed.*")

        choices = [f"{k}.  {v}" for k, v in q["options"].items()]
        user_answers[i] = st.radio(
            "Select answer",
            choices,
            key=f"ans_{selected_topic}_{num_questions}_{i}",
            index=None,
            label_visibility="collapsed"
        )

# Live Progress Bar before Submit
answered_count = sum(1 for ans in user_answers.values() if ans is not None)
st.progress(
    answered_count / len(quiz_questions),
    text=f"Progress: {answered_count} of {len(quiz_questions)} questions answered"
)

# 8. Submit & Scorecard Review
st.write("")
if st.button("Check My Answers", type="primary"):
    st.session_state.submitted = True

if st.session_state.get("submitted"):
    score = 0
    for i, q in enumerate(quiz_questions):
        chosen = user_answers[i]
        correct_letter = q["answer"].strip().upper()
        if chosen and chosen.startswith(correct_letter):
            score += 1

    total = len(quiz_questions)
    pct = (score / total) * 100
    status_label = "Mastered! 🎉" if pct >= 70 else (
        "Passed 👍" if pct >= 50 else "Keep Pushing 💪")

    st.divider()
    st.subheader("🏆 Session Results")

    m1, m2, m3 = st.columns(3)
    m1.metric("Score", f"{score} / {total}")
    m2.metric("Accuracy", f"{pct:.1f}%")
    m3.metric("Performance", status_label)

    if pct >= 70:
        st.balloons()

    st.subheader("📖 Answer Key & Explanations")
    for i, q in enumerate(quiz_questions):
        chosen = user_answers[i]
        correct_letter = q["answer"].strip().upper()
        correct_text = q["options"].get(correct_letter, "")

        with st.container(border=True):
            if chosen and chosen.startswith(correct_letter):
                st.success(f"**Q{i+1}: Spot on!** ({chosen})")
            else:
                picked = chosen if chosen else "Skipped"
                st.error(
                    f"**Q{i+1}: Review Needed** — You chose: *{picked}* | Correct: **{correct_letter}. {correct_text}**")
            st.info(f"💡 **Explanation:** {q['explanation']}")

# 9. Personal Branded Footer
st.divider()
st.caption(
    "Designed & Built by **Mubarak Sule Mohammed** • GCE 0795 Computer Science Prep")
