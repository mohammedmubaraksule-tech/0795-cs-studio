# ⚡ 0795 CS Studio — GCE A-Level Computer Science Revision Platform

**Created & Engineered by Mubarak Sule Mohammed**

🔗 **Live Web App:** [Launch 0795 CS Studio](https://mubarak-0795.streamlit.app/)

---

## 📖 Overview
**0795 CS Studio** is an open-access, mobile-first interactive revision platform built for **Cameroon GCE Advanced Level Computer Science (0795)** candidates. Designed to eliminate the friction of studying from static PDFs, the platform turns 34 past GCE papers (2015–2026), Regional Mocks (2020–2026), and high-yield syllabus revision sets into a **2,000-question interactive practice studio** with instant grading and explanations.

---

## ✨ Key Features
* **2,000+ Standardized Paper 1 MCQs:** Combines real past Cameroon GCE papers, Regional Mocks, and curated 0795 Revision Sets.
* **Topic-Based Practice & Dynamic Mixing:** Filter by any of the 12 core GCE 0795 syllabus topics (or practice across all topics mixed), select your custom question count, and reshuffle anytime.
* **Instant Scorecard & Explanations:** Tracks live answer progress and delivers immediate accuracy metrics, corrections, and concise explanations upon submission.
* **Zero-Installation Mobile Experience:** Accessible from any smartphone or laptop browser and installable directly onto Android and iOS home screens.

---

## 🏗️ System Architecture & Tech Stack
The platform is built around a decoupled three-layer data and presentation architecture:

1. **Automated Extraction & Generation Pipeline (Python, Google GenAI SDK, Pydantic):**
   * Built an automated ingestion pipeline using `gemini-3.5-flash-lite` and strict Pydantic schemas (`ExamPaper` / `QuestionItem`) to parse 34 digital and scanned exam PDFs into validated JSON records.
   * Expanded the bank to 2,000 questions and normalized all entries across 12 standardized Cameroon GCE 0795 syllabus categories.
2. **Structured Data Layer (`gce_questions.json`):**
   * Stores 2,000 standardized question objects containing exam source, year, normalized syllabus topic, multiple-choice options, verified answer keys, and explanations.
3. **Interactive Web Frontend (`app.py` — Streamlit & Custom CSS):**
   * Responsive, card-based edtech interface cached with `@st.cache_data` for fast performance on mobile connections, hosted 24/7 via **Streamlit Community Cloud**.

---

## 📱 How Students Use It
1. Visit the live portal: `https://mubarak-0795.streamlit.app/`
2. Select a **Syllabus Topic** and choose the **Number of Questions** to practice.
3. Answer the questions and tap **Check My Answers** to view your score and itemized answer key.
4. *(Optional)* Tap your mobile browser menu (`⋮` on Android Chrome or `Share` on iOS Safari) and choose **Add to Home Screen** to install it as an app icon.

---

## 👨‍💻 Author
**Mubarak Sule Mohammed**  
*Creator, Data Architect & Lead Developer — 0795 CS Studio*  
GitHub: [@mohammedmubaraksule-tech](https://github.com)
Portfolio: [mohammedmubaraksule-tech.github.io](https://github.io).

