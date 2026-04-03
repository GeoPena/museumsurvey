import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt

st.title("Museum Survey Dashboard")

# =========================
# PASSWORD PROTECTION
# =========================

PASSWORD = "magna2026"  # cambia esto por la que quieras

def check_password():
    def password_entered():
        if st.session_state["password"] == PASSWORD:
            st.session_state["authenticated"] = True
        else:
            st.session_state["authenticated"] = False

    if "authenticated" not in st.session_state:
        st.text_input("Enter password", type="password", key="password", on_change=password_entered)
        return False
    elif not st.session_state["authenticated"]:
        st.text_input("Enter password", type="password", key="password", on_change=password_entered)
        st.error("Incorrect password")
        return False
    else:
        return True

if not check_password():
    st.stop()

# =========================
# LOAD DATA
# =========================
url = "https://docs.google.com/spreadsheets/d/1h8yIoTMsrvdoE00TuZKXLzREllELzW0ElauwelPGokI/export?format=csv"
df = pd.read_csv(url)

# Clean columns
df.columns = df.columns.str.strip()

df = df.rename(columns={
    "What is your age group?": "age",
    "What is your gender?": "gender",
    "Before today, were you aware of the Utah’s Ethnic and Mining Museum of Magna?": "awareness",
    "What has kept you from visiting the museum (or visiting more often)? (Select all that apply)": "barriers",
    "Which of the following would make you more likely to visit the museum? (Select up to three)": "motivators",
    "Knowing that there is a museum in Magna, how likely are you to visit the museum in the next 6 months?": "visit_likelihood"
})

# =========================
# BASIC METRICS
# =========================
st.subheader("Key Metrics")
st.write("Total responses:", len(df))

# =========================
# AWARENESS CHART
# =========================
st.subheader("Awareness")

awareness_counts = df["awareness"].value_counts()

fig1, ax1 = plt.subplots()
awareness_counts.plot(kind="bar", ax=ax1)
st.pyplot(fig1)

# =========================
# VISIT LIKELIHOOD
# =========================
st.subheader("Visit Likelihood")

likelihood_counts = df["visit_likelihood"].value_counts()

fig2, ax2 = plt.subplots()
likelihood_counts.plot(kind="bar", ax=ax2)
st.pyplot(fig2)

# =========================
# BARRIERS
# =========================
st.subheader("Top Barriers")

df["barriers"] = df["barriers"].fillna("")
df["barriers"] = df["barriers"].str.replace(r"\s*,\s*", ",", regex=True)

barriers = df["barriers"].str.get_dummies(sep=",")
barrier_counts = barriers.sum().sort_values(ascending=False)

fig3, ax3 = plt.subplots()
barrier_counts.plot(kind="bar", ax=ax3)
st.pyplot(fig3)

# =========================
# MOTIVATORS
# =========================
st.subheader("Top Motivators")

df["motivators"] = df["motivators"].fillna("")
df["motivators"] = df["motivators"].str.replace(r"\s*,\s*", ",", regex=True)

motivators = df["motivators"].str.get_dummies(sep=",")
motivator_counts = motivators.sum().sort_values(ascending=False)

fig4, ax4 = plt.subplots()
motivator_counts.plot(kind="bar", ax=ax4)
st.pyplot(fig4)