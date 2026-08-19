import json
from abc import ABC, abstractmethod
from pathlib import Path
from datetime import datetime

import streamlit as st
import pandas as pd

# ----------------------------------------------------------------------------
# Data layer
# ----------------------------------------------------------------------------

DATABASE = "school_informations.json"


def load_data():
    if Path(DATABASE).exists():
        with open(DATABASE, "r") as f:
            content = f.read()
            if content:
                return json.loads(content)
    return {"students": [], "teachers": []}


def save_data(data):
    with open(DATABASE, "w") as f:
        json.dump(data, f, indent=4)


if "data" not in st.session_state:
    st.session_state.data = load_data()

data = st.session_state.data


class Persons(ABC):
    @abstractmethod
    def get_role(self):
        pass

    @abstractmethod
    def register(self, **kwargs):
        pass

    @staticmethod
    def validate_email(email_id):
        return "@" in email_id and "." in email_id


class Students(Persons):
    def get_role(self):
        return "students"

    def register(self, name, age, email_id, roll_no):
        if not Persons.validate_email(email_id):
            return False, "That email is missing an @ or a dot — try again."
        for s in data["students"]:
            if s["roll_no"] == roll_no:
                return False, f"Roll no. {roll_no} is already on the register."
        data["students"].append(
            {
                "name": name,
                "age": age,
                "email_id": email_id,
                "roll_no": roll_no,
                "grade": {},
            }
        )
        save_data(data)
        return True, f"{name} is enrolled. Roll no. {roll_no}."

    def add_grade(self, roll_no, subject, marks):
        for s in data["students"]:
            if s["roll_no"] == roll_no:
                s["grade"][subject] = marks
                save_data(data)
                return True, f"{subject} — {marks} recorded for {s['name']}."
        return False, "No student with that roll number."

    def delete(self, roll_no):
        before = len(data["students"])
        data["students"] = [s for s in data["students"] if s["roll_no"] != roll_no]
        if len(data["students"]) < before:
            save_data(data)
            return True, "Student removed from the register."
        return False, "No student with that roll number."


class Teachers(Persons):
    def get_role(self):
        return "teachers"

    def register(self, name, age, subject, email_id, Id):
        if not Persons.validate_email(email_id):
            return False, "That email is missing an @ or a dot — try again."
        for t in data["teachers"]:
            if t["Id"] == Id:
                return False, f"Staff ID {Id} is already in the ledger."
        data["teachers"].append(
            {"name": name, "age": age, "subject": subject, "email_id": email_id, "Id": Id}
        )
        save_data(data)
        return True, f"{name} is on staff. ID {Id}."

    def delete(self, Id):
        before = len(data["teachers"])
        data["teachers"] = [t for t in data["teachers"] if t["Id"] != Id]
        if len(data["teachers"]) < before:
            save_data(data)
            return True, "Teacher removed from the ledger."
        return False, "No teacher with that staff ID."


stud = Students()
tech = Teachers()


def letter_and_ink(avg):
    """Return (stamp text, ink color) for an average score."""
    if avg >= 90:
        return "HONOR ROLL", "#2f5d3a"
    if avg >= 75:
        return "PASSED", "#2f5d3a"
    if avg >= 50:
        return "SATISFACTORY", "#a8791f"
    return "NEEDS WORK", "#a13a34"


# ----------------------------------------------------------------------------
# Page + theme
# ----------------------------------------------------------------------------

st.set_page_config(page_title="The Classroom Ledger", page_icon="📖", layout="wide")

st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700;900&family=Courier+Prime:wght@400;700&family=Caveat:wght@600;700&display=swap');

:root{
  --paper:#F6F1E4;
  --paper-line:#E4DBC4;
  --margin-red:#C1443D;
  --ink:#2B2A28;
  --chalkboard:#1F3B2C;
  --chalkboard-line:#2C4F3B;
  --gold:#C79A3E;
  --pass-green:#2f5d3a;
}

html, body, [class*="css"]  { color: var(--ink); }

.stApp{
  background-color: var(--paper);
  background-image:
    repeating-linear-gradient(var(--paper) 0px, var(--paper) 34px, var(--paper-line) 35px);
  background-attachment: local;
}

section.main > div.block-container{
  border-left: 2px solid var(--margin-red);
  padding-left: 3rem !important;
  max-width: 1100px;
}

h1, h2, h3 {
  font-family: 'Playfair Display', Georgia, serif !important;
  color: var(--ink) !important;
  letter-spacing: 0.2px;
}

h1 { font-weight: 900 !important; }

.ledger-eyebrow{
  font-family: 'Courier Prime', 'Courier New', monospace;
  text-transform: uppercase;
  letter-spacing: 3px;
  font-size: 0.75rem;
  color: var(--margin-red);
  margin-bottom: -0.4rem;
}

.handwritten{
  font-family: 'Caveat', cursive;
  font-size: 1.4rem;
  color: var(--margin-red);
  transform: rotate(-1.5deg);
  display:inline-block;
}

section[data-testid="stSidebar"]{
  background-color: var(--chalkboard);
  background-image: repeating-linear-gradient(var(--chalkboard) 0px, var(--chalkboard) 33px, var(--chalkboard-line) 34px);
}
section[data-testid="stSidebar"] * { color: #F1EAD4 !important; }
section[data-testid="stSidebar"] h1, section[data-testid="stSidebar"] h2, section[data-testid="stSidebar"] h3{
  font-family: 'Playfair Display', Georgia, serif !important;
}
section[data-testid="stSidebar"] .stRadio label{
  font-family: 'Courier Prime', monospace;
}

.stDataFrame, .stMetric, table, code {
  font-family: 'Courier Prime', 'Courier New', monospace !important;
}

div[data-testid="stMetric"]{
  background: #fffdf6;
  border: 1px solid var(--paper-line);
  border-left: 4px solid var(--margin-red);
  padding: 0.6rem 0.9rem;
  border-radius: 2px;
}

.stButton>button, .stFormSubmitButton>button{
  font-family: 'Courier Prime', monospace;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 1.5px;
  color: var(--margin-red) !important;
  background: transparent !important;
  border: 2px solid var(--margin-red) !important;
  border-radius: 3px;
  padding: 0.4rem 1.1rem;
  transition: transform 0.08s ease-in;
}
.stButton>button:hover, .stFormSubmitButton>button:hover{
  transform: rotate(-1deg) scale(1.02);
  background: rgba(193,68,61,0.08) !important;
}

hr{ border-top: 1px dashed var(--paper-line); }

.stamp-wrap{ display:flex; justify-content:flex-end; margin-top:-3.2rem; margin-bottom: 1rem; }
.stamp{
  font-family: 'Playfair Display', Georgia, serif;
  font-weight: 900;
  font-size: 1.05rem;
  letter-spacing: 2px;
  text-transform: uppercase;
  border: 3px double currentColor;
  border-radius: 50%;
  width: 132px; height: 132px;
  display:flex; align-items:center; justify-content:center;
  text-align:center;
  transform: rotate(-9deg);
  opacity: 0.88;
  line-height: 1.15;
  padding: 8px;
}

.card-tab{
  background:#fffdf6;
  border:1px solid var(--paper-line);
  border-left: 4px solid var(--gold);
  padding: 1rem 1.2rem;
  margin-bottom: 0.6rem;
}
</style>
""",
    unsafe_allow_html=True,
)

# ----------------------------------------------------------------------------
# Sidebar navigation
# ----------------------------------------------------------------------------

with st.sidebar:
    st.markdown("### 📖 The Classroom Ledger")
    st.caption(datetime.now().strftime("%A · %d %b %Y"))
    st.markdown("---")
    page = st.radio(
        "Go to",
        [
            "🏠 Front Desk",
            "✏️ Enroll a Student",
            "🍎 Enroll a Teacher",
            "📊 Record a Grade",
            "🎓 Student Report Card",
            "🧑‍🏫 Teacher Card",
            "📚 Full Register",
        ],
        label_visibility="collapsed",
    )
    st.markdown("---")
    st.caption(f"{len(data['students'])} students · {len(data['teachers'])} teachers on file")

# ----------------------------------------------------------------------------
# Pages
# ----------------------------------------------------------------------------

if page == "🏠 Front Desk":
    st.markdown('<div class="ledger-eyebrow">Welcome</div>', unsafe_allow_html=True)
    st.title("The Classroom Ledger")
    st.markdown(
        '<span class="handwritten">— kept in good order, one entry at a time</span>',
        unsafe_allow_html=True,
    )
    st.write("")

    c1, c2, c3 = st.columns(3)
    c1.metric("Students enrolled", len(data["students"]))
    c2.metric("Teachers on staff", len(data["teachers"]))
    all_marks = [m for s in data["students"] for m in s["grade"].values()]
    c3.metric("Average mark (school-wide)", f"{sum(all_marks)/len(all_marks):.1f}" if all_marks else "—")

    st.write("")
    st.markdown("Use the chalkboard menu on the left to enroll people, record grades, or pull up a report card.")

    if data["students"]:
        st.write("")
        st.subheader("Recently enrolled")
        recent = pd.DataFrame(
            [{"Roll No.": s["roll_no"], "Name": s["name"], "Age": s["age"]} for s in data["students"][-5:]]
        )
        st.dataframe(recent, hide_index=True, use_container_width=True)

elif page == "✏️ Enroll a Student":
    st.markdown('<div class="ledger-eyebrow">New entry</div>', unsafe_allow_html=True)
    st.title("Enroll a Student")
    with st.form("student_form", clear_on_submit=True):
        col1, col2 = st.columns(2)
        name = col1.text_input("Full name")
        age = col2.number_input("Age", min_value=3, max_value=100, step=1)
        email_id = col1.text_input("Email")
        roll_no = col2.text_input("Roll number")
        submitted = st.form_submit_button("Stamp & enroll")
    if submitted:
        if not name or not email_id or not roll_no:
            st.warning("Fill in every field before stamping the entry.")
        else:
            ok, msg = stud.register(name, int(age), email_id, roll_no)
            (st.success if ok else st.error)(msg)

elif page == "🍎 Enroll a Teacher":
    st.markdown('<div class="ledger-eyebrow">New entry</div>', unsafe_allow_html=True)
    st.title("Enroll a Teacher")
    with st.form("teacher_form", clear_on_submit=True):
        col1, col2 = st.columns(2)
        name = col1.text_input("Full name")
        age = col2.number_input("Age", min_value=18, max_value=100, step=1)
        subject = col1.text_input("Subject taught")
        email_id = col2.text_input("Email")
        Id = col1.text_input("Staff ID")
        submitted = st.form_submit_button("Stamp & enroll")
    if submitted:
        if not name or not subject or not email_id or not Id:
            st.warning("Fill in every field before stamping the entry.")
        else:
            ok, msg = tech.register(name, int(age), subject, email_id, Id)
            (st.success if ok else st.error)(msg)

elif page == "📊 Record a Grade":
    st.markdown('<div class="ledger-eyebrow">Gradebook</div>', unsafe_allow_html=True)
    st.title("Record a Grade")
    if not data["students"]:
        st.info("No students enrolled yet — add one first.")
    else:
        options = {f"{s['name']}  ·  roll {s['roll_no']}": s["roll_no"] for s in data["students"]}
        with st.form("grade_form", clear_on_submit=True):
            choice = st.selectbox("Student", list(options.keys()))
            col1, col2 = st.columns(2)
            subject = col1.text_input("Subject")
            marks = col2.number_input("Marks obtained", min_value=0.0, max_value=100.0, step=0.5)
            submitted = st.form_submit_button("Enter into ledger")
        if submitted:
            if not subject:
                st.warning("Name the subject before recording a mark.")
            else:
                ok, msg = stud.add_grade(options[choice], subject, marks)
                (st.success if ok else st.error)(msg)

elif page == "🎓 Student Report Card":
    st.markdown('<div class="ledger-eyebrow">On file</div>', unsafe_allow_html=True)
    st.title("Student Report Card")
    if not data["students"]:
        st.info("No students enrolled yet.")
    else:
        options = {f"{s['name']}  ·  roll {s['roll_no']}": s["roll_no"] for s in data["students"]}
        choice = st.selectbox("Pull the card for", list(options.keys()))
        s = next(x for x in data["students"] if x["roll_no"] == options[choice])
        grades = s["grade"]
        avg = sum(grades.values()) / len(grades) if grades else 0
        stamp_text, ink = letter_and_ink(avg) if grades else ("UNGRADED", "#8a8578")

        left, right = st.columns([3, 1])
        with left:
            st.subheader(s["name"])
            st.caption(f"Roll no. {s['roll_no']}  ·  Age {s['age']}  ·  {s['email_id']}")
        with right:
            st.markdown(
                f'<div class="stamp-wrap"><div class="stamp" style="color:{ink};">{stamp_text}</div></div>',
                unsafe_allow_html=True,
            )

        st.write("")
        if grades:
            df = pd.DataFrame({"Subject": list(grades.keys()), "Marks": list(grades.values())})
            c1, c2 = st.columns([1, 1])
            c1.dataframe(df, hide_index=True, use_container_width=True)
            c2.bar_chart(df.set_index("Subject"))
            st.metric("Average", f"{avg:.1f}")
        else:
            st.write("No grades recorded yet.")

        st.write("")
        with st.expander("Remove this student from the register"):
            st.caption("This can't be undone.")
            if st.button("Delete student", key="del_student"):
                ok, msg = stud.delete(s["roll_no"])
                (st.success if ok else st.error)(msg)
                if ok:
                    st.rerun()

elif page == "🧑‍🏫 Teacher Card":
    st.markdown('<div class="ledger-eyebrow">On file</div>', unsafe_allow_html=True)
    st.title("Teacher Card")
    if not data["teachers"]:
        st.info("No teachers enrolled yet.")
    else:
        options = {f"{t['name']}  ·  ID {t['Id']}": t["Id"] for t in data["teachers"]}
        choice = st.selectbox("Pull the card for", list(options.keys()))
        t = next(x for x in data["teachers"] if x["Id"] == options[choice])
        st.markdown(
            f"""
<div class="card-tab">
<h3 style="margin-top:0;">{t['name']}</h3>
Staff ID <code>{t['Id']}</code> &nbsp;·&nbsp; Age {t['age']}<br>
Subject: <b>{t['subject']}</b><br>
Email: {t['email_id']}
</div>
""",
            unsafe_allow_html=True,
        )

        with st.expander("Remove this teacher from the ledger"):
            st.caption("This can't be undone.")
            if st.button("Delete teacher", key="del_teacher"):
                ok, msg = tech.delete(t["Id"])
                (st.success if ok else st.error)(msg)
                if ok:
                    st.rerun()

elif page == "📚 Full Register":
    st.markdown('<div class="ledger-eyebrow">Everyone on file</div>', unsafe_allow_html=True)
    st.title("Full Register")

    search = st.text_input("Search by name", placeholder="Type a name to filter both lists…")

    tab1, tab2 = st.tabs(["Students", "Teachers"])
    with tab1:
        students = data["students"]
        if search:
            students = [s for s in students if search.lower() in s["name"].lower()]
        if students:
            rows = []
            for s in students:
                avg = sum(s["grade"].values()) / len(s["grade"]) if s["grade"] else None
                rows.append(
                    {
                        "Roll No.": s["roll_no"],
                        "Name": s["name"],
                        "Age": s["age"],
                        "Email": s["email_id"],
                        "Subjects graded": len(s["grade"]),
                        "Average": round(avg, 1) if avg is not None else "—",
                    }
                )
            st.dataframe(pd.DataFrame(rows), hide_index=True, use_container_width=True)
        else:
            st.write("No matching students.")
    with tab2:
        teachers = data["teachers"]
        if search:
            teachers = [t for t in teachers if search.lower() in t["name"].lower()]
        if teachers:
            rows = [
                {"ID": t["Id"], "Name": t["name"], "Age": t["age"], "Subject": t["subject"], "Email": t["email_id"]}
                for t in teachers
            ]
            st.dataframe(pd.DataFrame(rows), hide_index=True, use_container_width=True)
        else:
            st.write("No matching teachers.")