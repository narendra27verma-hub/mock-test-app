import streamlit as st
import streamlit.components.v1 as components

# Page Configuration
st.set_page_config(page_title="Mock Test App", layout="centered")

st.title("📝 Quant & English Mock Test")
st.write("Total Questions: 20 | Correct: +1 | Incorrect: -0.25")
st.markdown("---")

# 30-Minute Countdown Timer
components.html("""
    <div style="font-family: sans-serif; font-size:20px; font-weight:bold; color:#d9534f; text-align:center; padding:12px; background:#f9f2f4; border-radius:8px; border: 2px solid #d9534f;">
        ⏱️ Time Remaining: <span id="time">30:00</span>
    </div>
    <script>
        var duration = 30 * 60; // 30 minutes in seconds
        var display = document.querySelector('#time');
        var timer = duration, minutes, seconds;
        var interval = setInterval(function () {
            minutes = parseInt(timer / 60, 10);
            seconds = parseInt(timer % 60, 10);

            minutes = minutes < 10 ? "0" + minutes : minutes;
            seconds = seconds < 10 ? "0" + seconds : seconds;

            display.textContent = minutes + ":" + seconds;

            if (--timer < 0) {
                clearInterval(interval);
                display.textContent = "00:00";
                alert("Time is up! Please submit your test.");
            }
        }, 1000);
    </script>
""", height=80)

st.markdown("---")

# Answer Key
answers = {
    'q1': 'C', 'q2': 'C', 'q3': 'C', 'q4': 'A', 'q5': 'A',
    'q6': 'B', 'q7': 'B', 'q8': 'A', 'q9': 'B', 'q10': 'A',
    'q11': 'A', 'q12': 'B', 'q13': 'A', 'q14': 'C', 'q15': 'B',
    'q16': 'A', 'q17': 'C', 'q18': 'B', 'q19': 'B', 'q20': 'A'
}

# Questions List
questions = [
    {"id": "q1", "text": "Q1. In a T20 match, Team A scored a total of 180 runs. The top three batsmen scored 20%, 25%, and 30% of the total runs. How many runs were scored by the rest?", "options": ["A) 35", "B) 40", "C) 45", "D) 50"]},
    {"id": "q2", "text": "Q2. One-word substitution: Knowing everything.", "options": ["A) Omnipresent", "B) Omnipotent", "C) Omniscient", "D) Infallible"]},
    {"id": "q3", "text": "Q3. From his monthly salary, Shyam deducts 10% for tax. From the remaining, he spends 30% on household expenses and 20% on EMI. He saves Rs. 18000. Find gross salary.", "options": ["A) Rs. 35000", "B) Rs. 36000", "C) Rs. 40000", "D) Rs. 45000"]},
    {"id": "q4", "text": "Q4. One-word substitution: One who is unable to pay debts.", "options": ["A) Insolvent", "B) Indigent", "C) Affluent", "D) Mercenary"]},
    {"id": "q5", "text": "Q5. A sells an article to B at 20% profit, B to C at 25% profit. If C pays Rs. 1500, what did A pay?", "options": ["A) Rs. 1000", "B) Rs. 1200", "C) Rs. 900", "D) Rs. 1100"]},
    {"id": "q6", "text": "Q6. One-word substitution: One who does not believe in the existence of God.", "options": ["A) Agnostic", "B) Atheist", "C) Theist", "D) Ascetic"]},
    {"id": "q7", "text": "Q7. An article was sold at 10% loss. Had it been sold for Rs. 90 more, profit would be 5%. Find cost price.", "options": ["A) Rs. 500", "B) Rs. 600", "C) Rs. 750", "D) Rs. 800"]},
    {"id": "q8", "text": "Q8. Population increases by 10% in 1st year, decreases by 10% in 2nd year. If current is 10,000, population after 2 years?", "options": ["A) 9,900", "B) 10,000", "C) 10,100", "D) 9,800"]},
    {"id": "q9", "text": "Q9. One-word substitution: A state of disorder due to absence of government.", "options": ["A) Plutocracy", "B) Anarchy", "C) Autocracy", "D) Democracy"]},
    {"id": "q10", "text": "Q10. Student got 30% and failed by 12 marks. Another got 40% and 28 marks more than pass mark. Passing percentage?", "options": ["A) 33%", "B) 35%", "C) 38%", "D) 40%"]},
    {"id": "q11", "text": "Q11. One-word substitution: Speech made without previous preparation.", "options": ["A) Extempore", "B) Debate", "C) Rehearsal", "D) Oration"]},
    {"id": "q12", "text": "Q12. Candidate secured 62% votes and elected by margin of 144 votes. Total votes?", "options": ["A) 500", "B) 600", "C) 700", "D) 800"]},
    {"id": "q13", "text": "Q13. One-word substitution: Inscription on a tombstone.", "options": ["A) Epitaph", "B) Epilogue", "C) Eulogy", "D) Elegy"]},
    {"id": "q14", "text": "Q14. Price of flour lowered by 50%. How much % usage can increase for same expenditure?", "options": ["A) 50%", "B) 75%", "C) 100%", "D) 150%"]},
    {"id": "q15", "text": "Q15. One-word substitution: Scientific study of insects.", "options": ["A) Etymology", "B) Entomology", "C) Anthropology", "D) Archaeology"]},
    {"id": "q16", "text": "Q16. One-word substitution: Something no longer in use.", "options": ["A) Obsolete", "B) Ancient", "C) Pristine", "D) Contemporary"]},
    {"id": "q17", "text": "Q17. Batsman scored 1200 runs. 45% against spin, rest against fast bowlers. Runs against fast bowlers?", "options": ["A) 540", "B) 600", "C) 660", "D) 720"]},
    {"id": "q18", "text": "Q18. One-word substitution: Person who loves or collects books.", "options": ["A) Philanthropist", "B) Bibliophile", "C) Numismatist", "D) Cartographer"]},
    {"id": "q19", "text": "Q19. Rita spends 30% income on household. Remaining: 40% electronics, 20% clothing. Saves Rs. 8400. Total income?", "options": ["A) Rs. 28000", "B) Rs. 30000", "C) Rs. 35000", "D) Rs. 40000"]},
    {"id": "q20", "text": "Q20. One-word substitution: Person with expert knowledge and refined taste.", "options": ["A) Connoisseur", "B) Amateur", "C) Novice", "D) Glutton"]}
]

user_answers = {}

# Test Form
with st.form("mock_test_form"):
    for q in questions:
        st.markdown(f"**{q['text']}**")
        user_answers[q["id"]] = st.radio("Select your answer:", q["options"], key=q["id"], index=None)
        st.write("---")
    
    submitted = st.form_submit_button("Submit Mock Test")

# Grading Logic
if submitted:
    correct = 0
    incorrect = 0
    unattempted = 0
    
    for q_id, ans in user_answers.items():
        if ans is None:
            unattempted += 1
        else:
            selected_letter = ans[0] # Extracts 'A', 'B', 'C', or 'D'
            if selected_letter == answers[q_id]:
                correct += 1
            else:
                incorrect += 1
                
    total_score = (correct * 1.0) - (incorrect * 0.25)
    
    st.success("🎉 Test Submitted Successfully!")
    st.metric(label="Your Score", value=f"{total_score:.2f} / 20")
    st.write(f"✅ **Correct:** {correct} (+{correct} marks)")
    st.write(f"❌ **Incorrect:** {incorrect} (-{incorrect * 0.25:.2f} marks)")
    st.write(f"⚪ **Unattempted:** {unattempted} (0 marks)")
