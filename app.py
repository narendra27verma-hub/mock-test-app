import html
import time
from datetime import datetime
import streamlit as st

# --- Exam Configuration ---
EXAM_TITLE = "IBPS English Language Mock Test"
TOTAL_MINUTES = 20
TOTAL_SECONDS = TOTAL_MINUTES * 60   # 20 minutes
MARKS_CORRECT = 1.00
MARKS_WRONG = 0.25
PASSING_MARKS = 8.00
TOTAL_QUESTIONS = 20
LETTERS = ["A", "B", "C", "D", "E"]

# --- Question Bank (No Answer Key Stored Here) ---
QUESTIONS = [
    # Section A: Grammatical Errors (Q1-Q8)
    {
        "id": 1,
        "section": "Grammatical Errors",
        "text": "Neither the regional manager (A) / nor the branch officers (B) / has submitted the quarterly audit report (C) / before the stipulated deadline. (D) / No error (E)",
        "options": [
            "(A) Neither the regional manager",
            "(B) nor the branch officers",
            "(C) has submitted the quarterly audit report",
            "(D) before the stipulated deadline.",
            "(E) No error",
        ],
    },
    {
        "id": 2,
        "section": "Grammatical Errors",
        "text": "Scarcely had the train (A) / left the platform than (B) / the passengers heard a loud (C) / announcement about the delay. (D) / No error (E)",
        "options": [
            "(A) Scarcely had the train",
            "(B) left the platform than",
            "(C) the passengers heard a loud",
            "(D) announcement about the delay.",
            "(E) No error",
        ],
    },
    {
        "id": 3,
        "section": "Grammatical Errors",
        "text": "One of my colleague (A) / from the treasury department (B) / has been transferred to Mumbai (C) / for a three-year tenure. (D) / No error (E)",
        "options": [
            "(A) One of my colleague",
            "(B) from the treasury department",
            "(C) has been transferred to Mumbai",
            "(D) for a three-year tenure.",
            "(E) No error",
        ],
    },
    {
        "id": 4,
        "section": "Grammatical Errors",
        "text": "During the annual inspection, (A) / the auditor carefully examined (B) / every ledger and requested (C) / all relevant informations from the clerk. (D) / No error (E)",
        "options": [
            "(A) During the annual inspection,",
            "(B) the auditor carefully examined",
            "(C) every ledger and requested",
            "(D) all relevant informations from the clerk.",
            "(E) No error",
        ],
    },
    {
        "id": 5,
        "section": "Grammatical Errors",
        "text": "Senior citizens prefer (A) / investing in fixed deposits (B) / than risking their savings (C) / in volatile equity markets. (D) / No error (E)",
        "options": [
            "(A) Senior citizens prefer",
            "(B) investing in fixed deposits",
            "(C) than risking their savings",
            "(D) in volatile equity markets.",
            "(E) No error",
        ],
    },
    {
        "id": 6,
        "section": "Grammatical Errors",
        "text": "Despite of facing (A) / severe liquidity constraints, (B) / the cooperative bank managed (C) / to disburse all crop loans on time. (D) / No error (E)",
        "options": [
            "(A) Despite of facing",
            "(B) severe liquidity constraints,",
            "(C) the cooperative bank managed",
            "(D) to disburse all crop loans on time.",
            "(E) No error",
        ],
    },
    {
        "id": 7,
        "section": "Grammatical Errors",
        "text": "By the time the rescue team (A) / reached the flooded village, (B) / the local volunteers had already (C) / shifted the residents to higher ground. (D) / No error (E)",
        "options": [
            "(A) By the time the rescue team",
            "(B) reached the flooded village,",
            "(C) the local volunteers had already",
            "(D) shifted the residents to higher ground.",
            "(E) No error",
        ],
    },
    {
        "id": 8,
        "section": "Grammatical Errors",
        "text": "She has been working (A) / as a probationary officer (B) / in this public-sector bank (C) / since five years. (D) / No error (E)",
        "options": [
            "(A) She has been working",
            "(B) as a probationary officer",
            "(C) in this public-sector bank",
            "(D) since five years.",
            "(E) No error",
        ],
    },
    # Section B: Phrasal Verbs (Q9-Q14)
    {
        "id": 9,
        "section": "Phrasal Verbs",
        "text": "Due to unforeseen technical glitches, the board decided to __________ the annual general meeting until next Monday.",
        "options": [
            "(A) put on",
            "(B) put out",
            "(C) put off",
            "(D) put up",
            "(E) put down",
        ],
    },
    {
        "id": 10,
        "section": "Phrasal Verbs",
        "text": "It is never wise to __________ someone just because they come from a humble background.",
        "options": [
            "(A) look forward to",
            "(B) look down on",
            "(C) look into",
            "(D) look up to",
            "(E) look after",
        ],
    },
    {
        "id": 11,
        "section": "Phrasal Verbs",
        "text": "The forensic auditors promised to __________ the suspicious transactions reported in the cooperative society's ledger.",
        "options": [
            "(A) look into",
            "(B) break into",
            "(C) run into",
            "(D) get into",
            "(E) fall into",
        ],
    },
    {
        "id": 12,
        "section": "Phrasal Verbs",
        "text": "After running a small printing business for twelve years, he had to __________ it __________ because of declining demand.",
        "options": [
            "(A) bring ... up",
            "(B) set ... up",
            "(C) take ... up",
            "(D) wind ... up",
            "(E) build ... up",
        ],
    },
    {
        "id": 13,
        "section": "Phrasal Verbs",
        "text": "Having lost both her parents in childhood, Meera was __________ by her maternal grandparents with immense affection.",
        "options": [
            "(A) brought about",
            "(B) brought forward",
            "(C) brought out",
            "(D) brought off",
            "(E) brought up",
        ],
    },
    {
        "id": 14,
        "section": "Phrasal Verbs",
        "text": "When the chief accountant unexpectedly resigned, his deputy had to __________ the department's operations temporarily.",
        "options": [
            "(A) take after",
            "(B) take over",
            "(C) take back",
            "(D) take down",
            "(E) take off",
        ],
    },
    # Section C: One-Word Substitution (Q15-Q20)
    {
        "id": 15,
        "section": "One-Word Substitution",
        "text": "A person who is unable to pay their lawful debts",
        "options": [
            "(A) Insolvent",
            "(B) Philanthropist",
            "(C) Stoic",
            "(D) Frugal",
            "(E) Hoarder",
        ],
    },
    {
        "id": 16,
        "section": "One-Word Substitution",
        "text": "One who possesses unlimited power or authority",
        "options": [
            "(A) Omnipresent",
            "(B) Omniscient",
            "(C) Omnivorous",
            "(D) Omnipotent",
            "(E) Oligarch",
        ],
    },
    {
        "id": 17,
        "section": "One-Word Substitution",
        "text": "A person who doubts the truth or validity of accepted beliefs and claims",
        "options": [
            "(A) Optimist",
            "(B) Altruist",
            "(C) Sceptic",
            "(D) Polyglot",
            "(E) Pacifist",
        ],
    },
    {
        "id": 18,
        "section": "One-Word Substitution",
        "text": "Handwriting that is impossible or extremely difficult to read",
        "options": [
            "(A) Ineligible",
            "(B) Indelible",
            "(C) Inevitable",
            "(D) Infallible",
            "(E) Illegible",
        ],
    },
    {
        "id": 19,
        "section": "One-Word Substitution",
        "text": "A remedy believed to cure all diseases, ailments, or difficulties",
        "options": [
            "(A) Antidote",
            "(B) Panacea",
            "(C) Placebo",
            "(D) Analgesic",
            "(E) Antibiotic",
        ],
    },
    {
        "id": 20,
        "section": "One-Word Substitution",
        "text": "A speech delivered without any prior preparation",
        "options": [
            "(A) Soliloquy",
            "(B) Epilogue",
            "(C) Eulogy",
            "(D) Extempore",
            "(E) Prologue",
        ],
    },
]

st.set_page_config(
    page_title=EXAM_TITLE,
    page_icon="📝",
    layout="wide",
    initial_sidebar_state="expanded",
)


def load_answer_key():
    """Load the answer key strictly from Streamlit Secrets."""
    key_section = None
    try:
        key_section = st.secrets["ANSWER_KEY"]
    except Exception:
        key_section = None

    if key_section is None:
        st.error(
            "Exam configuration incomplete: please add [ANSWER_KEY] in "
            "Streamlit Secrets (Advanced settings -> Secrets on Streamlit Cloud, "
            "or locally in .streamlit/secrets.toml)."
        )
        st.stop()

    key_map = {str(k): str(v).strip().upper() for k, v in key_section.items()}
    missing = [str(q["id"]) for q in QUESTIONS if str(q["id"]) not in key_map]
    if missing:
        st.error(
            f"Answer key in Streamlit Secrets is missing question IDs: {', '.join(missing)}."
        )
        st.stop()

    invalid = [f"Q{k}={v}" for k, v in key_map.items() if v not in LETTERS]
    if invalid:
        st.error(
            f"Invalid option letters in ANSWER_KEY: {', '.join(invalid)}. Use A-E only."
        )
        st.stop()

    return key_map


def init_state():
    defaults = {
        "started": False,
        "submitted": False,
        "auto_submitted": False,
        "confirm_submit": False,
        "candidate_name": "",
        "roll_number": "",
        "start_time": None,
        "submit_time": None,
        "answers": {q["id"]: None for q in QUESTIONS},
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v


def save_answer(q_id: int, options: list):
    selected_label = st.session_state.get(f"radio_q_{q_id}")
    if selected_label in options:
        st.session_state.answers[q_id] = LETTERS[options.index(selected_label)]
    else:
        st.session_state.answers[q_id] = None


def clear_answer(q_id: int):
    st.session_state.answers[q_id] = None
    st.session_state[f"radio_q_{q_id}"] = None


def finalize_exam(auto: bool = False):
    st.session_state.submitted = True
    st.session_state.auto_submitted = auto
    st.session_state.confirm_submit = False
    if st.session_state.submit_time is None:
        st.session_state.submit_time = time.time()


def format_mm_ss(seconds: int) -> str:
    mins, secs = divmod(max(0, seconds), 60)
    return f"{mins:02d}:{secs:02d}"


def calculate_score(answer_key: dict) -> dict:
    correct = 0
    wrong = 0
    unattempted = 0
    for q in QUESTIONS:
        qid = q["id"]
        chosen = st.session_state.answers.get(qid)
        if chosen is None:
            unattempted += 1
        elif chosen == answer_key[str(qid)]:
            correct += 1
        else:
            wrong += 1

    attempted = correct + wrong
    net_score = (correct * MARKS_CORRECT) - (wrong * MARKS_WRONG)
    accuracy = (correct / attempted * 100.0) if attempted > 0 else 0.0
    passed = net_score >= PASSING_MARKS
    return {
        "correct": correct,
        "wrong": wrong,
        "unattempted": unattempted,
        "attempted": attempted,
        "net_score": net_score,
        "accuracy": accuracy,
        "passed": passed,
    }


@st.fragment(run_every=1)
def render_live_timer():
    elapsed = time.time() - st.session_state.start_time
    remaining = max(0, int(TOTAL_SECONDS - elapsed))

    if remaining <= 60:
        bg, border, text_color, label = "#fee2e2", "#ef4444", "#991b1b", "URGENT - Time Running Out"
    elif remaining <= 300:
        bg, border, text_color, label = "#fef3c7", "#f59e0b", "#92400e", "Final 5 Minutes"
    else:
        bg, border, text_color, label = "#ecfdf5", "#10b981", "#065f46", "Time Remaining"

    st.markdown(
        f"""
        <div style="background:{bg}; border:2px solid {border}; border-radius:10px;
                    padding:12px; text-align:center; margin-bottom:8px;">
            <div style="font-size:12px; font-weight:600; color:{text_color}; letter-spacing:0.5px;">
                {label}
            </div>
            <div style="font-size:32px; font-weight:800; color:{text_color}; font-variant-numeric:tabular-nums;">
                {format_mm_ss(remaining)}
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.progress(remaining / TOTAL_SECONDS)

    if remaining == 0 and not st.session_state.submitted:
        finalize_exam(auto=True)
        st.rerun(scope="app")


def render_welcome_screen():
    st.title(f"📝 {EXAM_TITLE}")
    st.caption("Official Online Practice Examination Portal")

    col1, col2 = st.columns([1.4, 1], gap="large")
    with col1:
        st.subheader("Exam Pattern & Rules")
        st.markdown(
            f"""
            | Parameter | Details |
            | :--- | :--- |
            | **Total Questions** | {TOTAL_QUESTIONS} MCQs (5 options: A-E) |
            | **Sections** | Grammatical Errors (8), Phrasal Verbs (6), One-Word Substitution (6) |
            | **Duration** | {TOTAL_MINUTES} Minutes (auto-submits when time expires) |
            | **Marking Scheme** | **+{MARKS_CORRECT:.2f}** correct / **-{MARKS_WRONG:.2f}** wrong / **0.00** unattempted |
            | **Maximum Marks** | {TOTAL_QUESTIONS * MARKS_CORRECT:.2f} |
            | **Passing Marks** | **{PASSING_MARKS:.2f} / {TOTAL_QUESTIONS * MARKS_CORRECT:.2f}** |
            | **Answer Key** | Hidden after submission (published separately) |
            """
        )
        st.info(
            "Read every question carefully. You can change or clear any response "
            "before final submission. After submitting, only your marks and "
            "Pass/Fail status will be displayed."
        )

    with col2:
        st.subheader("Candidate Registration")
        with st.form("start_exam_form"):
            name = st.text_input("Full Name *", placeholder="Enter your full name")
            roll = st.text_input("Roll Number / ID (optional)", placeholder="e.g., IBPS-2026-001")
            agree = st.checkbox(
                f"I have read the instructions and am ready to start the {TOTAL_MINUTES}-minute timer."
            )
            submitted_start = st.form_submit_button(
                "Start Mock Test", type="primary", use_container_width=True
            )
            if submitted_start:
                if not name.strip():
                    st.warning("Please enter your full name to begin.")
                elif not agree:
                    st.warning("Please confirm that you have read the instructions.")
                else:
                    st.session_state.candidate_name = name.strip()
                    st.session_state.roll_number = roll.strip() or "N/A"
                    st.session_state.started = True
                    st.session_state.start_time = time.time()
                    st.rerun()


def render_exam_screen():
    if (time.time() - st.session_state.start_time) >= TOTAL_SECONDS:
        finalize_exam(auto=True)
        st.rerun()

    attempted_count = sum(1 for v in st.session_state.answers.values() if v is not None)
    unattempted_count = TOTAL_QUESTIONS - attempted_count

    with st.sidebar:
        st.markdown(f"### 👤 {st.session_state.candidate_name}")
        st.caption(f"Roll No: {st.session_state.roll_number}")
        render_live_timer()

        st.divider()
        st.markdown(
            f"**Progress:** {attempted_count} / {TOTAL_QUESTIONS} Answered "
            f"({unattempted_count} Left)"
        )

        st.markdown("**Question Status (Green = Answered)**")
        palette_html = '<div style="display:grid; grid-template-columns:repeat(5, 1fr); gap:6px; margin:8px 0 14px 0;">'
        for q in QUESTIONS:
            qid = q["id"]
            answered = st.session_state.answers.get(qid) is not None
            bg = "#16a34a" if answered else "#e5e7eb"
            fg = "#ffffff" if answered else "#374151"
            palette_html += (
                f'<div style="background:{bg}; color:{fg}; font-weight:700; '
                f'border-radius:6px; padding:6px 0; text-align:center; font-size:13px;">{qid}</div>'
            )
        palette_html += "</div>"
        st.markdown(palette_html, unsafe_allow_html=True)

        st.divider()
        if not st.session_state.confirm_submit:
            if st.button("Submit Test", type="primary", use_container_width=True):
                st.session_state.confirm_submit = True
                st.rerun()
        else:
            st.warning(
                f"You have answered **{attempted_count}/{TOTAL_QUESTIONS}** questions "
                f"({unattempted_count} unattempted). Submit now?"
            )
            c1, c2 = st.columns(2)
            with c1:
                if st.button("Yes, Submit", type="primary", use_container_width=True):
                    finalize_exam(auto=False)
                    st.rerun()
            with c2:
                if st.button("Cancel", use_container_width=True):
                    st.session_state.confirm_submit = False
                    st.rerun()

    st.title(EXAM_TITLE)
    st.caption(
        f"+{MARKS_CORRECT:.2f} correct | -{MARKS_WRONG:.2f} wrong | "
        f"Passing Marks: {PASSING_MARKS:.2f}/{TOTAL_QUESTIONS:.2f} | "
        "Correct answers will be published separately."
    )

    sections = [
        (
            "Section A: Grammatical Errors (Q1-Q8)",
            "Grammatical Errors",
            "Identify the part (A)-(D) containing a grammatical error, or choose (E) No error.",
        ),
        (
            "Section B: Phrasal Verbs (Q9-Q14)",
            "Phrasal Verbs",
            "Choose the phrasal verb that best completes each sentence.",
        ),
        (
            "Section C: One-Word Substitution (Q15-Q20)",
            "One-Word Substitution",
            "Select the word that best substitutes the given phrase.",
        ),
    ]

    for heading, sec_key, directions in sections:
        st.header(heading)
        st.caption(directions)
        for q in QUESTIONS:
            if q["section"] != sec_key:
                continue
            qid = q["id"]
            radio_key = f"radio_q_{qid}"
            saved_letter = st.session_state.answers.get(qid)
            if radio_key not in st.session_state:
                st.session_state[radio_key] = (
                    q["options"][LETTERS.index(saved_letter)]
                    if saved_letter in LETTERS
                    else None
                )

            with st.container(border=True):
                st.markdown(f"**Q{qid}.** {q['text']}")
                st.radio(
                    label=f"Select answer for Question {qid}",
                    options=q["options"],
                    key=radio_key,
                    label_visibility="collapsed",
                    on_change=save_answer,
                    args=(qid, q["options"]),
                )
                if saved_letter is not None:
                    st.button(
                        "Clear Response",
                        key=f"clear_q_{qid}",
                        on_click=clear_answer,
                        args=(qid,),
                    )

    st.divider()
    col_end = st.columns([2, 1, 2])[1]
    with col_end:
        if not st.session_state.confirm_submit:
            if st.button("Final Submit Exam", type="primary", use_container_width=True):
                st.session_state.confirm_submit = True
                st.rerun()
        else:
            st.warning(
                f"Confirm final submission? ({attempted_count}/{TOTAL_QUESTIONS} answered)"
            )
            b1, b2 = st.columns(2)
            with b1:
                if st.button("Confirm", type="primary", key="confirm_bottom", use_container_width=True):
                    finalize_exam(auto=False)
                    st.rerun()
            with b2:
                if st.button("Back", key="cancel_bottom", use_container_width=True):
                    st.session_state.confirm_submit = False
                    st.rerun()


def render_scorecard(answer_key: dict):
    result = calculate_score(answer_key)
    max_marks = TOTAL_QUESTIONS * MARKS_CORRECT
    elapsed_secs = min(
        TOTAL_SECONDS,
        int((st.session_state.submit_time or time.time()) - st.session_state.start_time),
    )

    st.title("📊 Exam Result Scorecard")
    if st.session_state.auto_submitted:
        st.warning(f"Time expired ({TOTAL_MINUTES:02d}:00). Your exam was automatically submitted.")
    else:
        st.success("Your test has been submitted successfully.")

    status_text = "PASS" if result["passed"] else "FAIL"
    status_bg = "#dcfce7" if result["passed"] else "#fee2e2"
    status_border = "#16a34a" if result["passed"] else "#dc2626"
    status_color = "#166534" if result["passed"] else "#991b1b"

    safe_name = html.escape(st.session_state.candidate_name)
    safe_roll = html.escape(st.session_state.roll_number)

    st.markdown(
        f"""
        <div style="background:{status_bg}; border:2px solid {status_border};
                    border-radius:12px; padding:24px; text-align:center; margin:16px 0;">
            <div style="font-size:14px; font-weight:600; color:{status_color};">
                Candidate: {safe_name} | Roll No: {safe_roll}
            </div>
            <div style="font-size:48px; font-weight:800; color:{status_color}; margin:8px 0;">
                {result['net_score']:.2f} / {max_marks:.2f}
            </div>
            <div style="display:inline-block; background:{status_border}; color:#ffffff;
                        font-weight:700; font-size:18px; padding:4px 20px; border-radius:999px;">
                {status_text} (Passing Marks: {PASSING_MARKS:.2f})
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.caption(f"Score Progress (Passing Threshold: {PASSING_MARKS:.2f} / {max_marks:.2f})")
    st.progress(max(0.0, min(1.0, result["net_score"] / max_marks)))

    c1, c2, c3, c4, c5 = st.columns(5)
    c1.metric("Attempted", f"{result['attempted']} / {TOTAL_QUESTIONS}")
    c2.metric("Correct (+1.00)", result["correct"])
    c3.metric("Wrong (-0.25)", result["wrong"])
    c4.metric("Unattempted", result["unattempted"])
    c5.metric("Time Taken", format_mm_ss(elapsed_secs))

    st.markdown(
        f"""
        **Score Calculation**
        * Positive Marks: `{result['correct']} x {MARKS_CORRECT:.2f} = +{result['correct'] * MARKS_CORRECT:.2f}`
        * Negative Deduction: `{result['wrong']} x {MARKS_WRONG:.2f} = -{result['wrong'] * MARKS_WRONG:.2f}`
        * **Final Net Score:** **`{result['net_score']:.2f} / {max_marks:.2f}`**
        * Accuracy (on attempted questions): **{result['accuracy']:.1f}%**
        """
    )

    st.info(
        "🔒 **Answer Sheet Withheld:** Individual correct answers and explanations "
        "are intentionally hidden in this portal and will be published separately."
    )

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    slip_text = (
        f"{EXAM_TITLE} - Score Slip\n"
        f"{'=' * 45}\n"
        f"Candidate Name : {st.session_state.candidate_name}\n"
        f"Roll Number    : {st.session_state.roll_number}\n"
        f"Submitted At   : {timestamp}\n"
        f"Time Taken     : {format_mm_ss(elapsed_secs)} / {TOTAL_MINUTES:02d}:00\n"
        f"{'-' * 45}\n"
        f"Total Questions: {TOTAL_QUESTIONS}\n"
        f"Attempted      : {result['attempted']}\n"
        f"Correct (+1.00): {result['correct']}\n"
        f"Wrong (-0.25)  : {result['wrong']}\n"
        f"Unattempted    : {result['unattempted']}\n"
        f"Positive Marks : +{result['correct'] * MARKS_CORRECT:.2f}\n"
        f"Negative Marks : -{result['wrong'] * MARKS_WRONG:.2f}\n"
        f"Net Score      : {result['net_score']:.2f} / {max_marks:.2f}\n"
        f"Passing Marks  : {PASSING_MARKS:.2f}\n"
        f"Result         : {status_text}\n"
        f"{'=' * 45}\n"
        "Note: Official answer sheet will be published separately.\n"
    )

    safe_file_roll = "".join(
        c if c.isalnum() or c in "-_" else "_" for c in st.session_state.roll_number
    )
    st.download_button(
        label="⬇️ Download Score Slip (.txt)",
        data=slip_text,
        file_name=f"IBPS_Score_Slip_{safe_file_roll}.txt",
        mime="text/plain",
        type="primary",
    )


def main():
    init_state()
    answer_key = load_answer_key()

    if not st.session_state.started:
        render_welcome_screen()
    elif not st.session_state.submitted:
        render_exam_screen()
    else:
        render_scorecard(answer_key)


if __name__ == "__main__":
    main()
