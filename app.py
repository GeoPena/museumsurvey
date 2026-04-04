import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns

# =========================
# APP CONFIG
# =========================
st.set_page_config(page_title="Museum Survey Dashboard", layout="wide")
st.title("Utah’s Ethnic and Mining Museum of Magna")
st.markdown("""
Welcome! This dashboard shows survey results from visitors and potential visitors.
Insights and recommendations are dynamically generated based on the survey data.
""")

# =========================
# PASSWORD PROTECTION
# =========================
PASSWORD = "magna2026"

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
url = "https://docs.google.com/spreadsheets/d/1WnKRwv-DK1nKpan2ZGZUomBi0pu3Wgc2bLaueLWs-Fk/export?format=csv&gid=1643439948"
df = pd.read_csv(url)
df.columns = df.columns.str.strip()

df = df.rename(columns={
    "What is your age group? (Multiple choice, required)": "age",
    "What is your gender?": "gender",
    "Before today, were you aware of the Utah’s Ethnic and Mining Museum of Magna?": "awareness",
    "What has kept you from visiting the museum (or visiting more often)? (Select all that apply)": "barriers",
    "Which of the following would make you more likely to visit the museum? (Select up to three)": "motivators",
    "Knowing that there is a museum in Magna, how likely are you to visit the museum in the next 6 months?": "visit_likelihood",
    "Based on your response above, can you elaborate?": "comments"
})

# =========================
# HANDLE EMPTY DATA
# =========================
if df.empty:
    st.warning("No survey results yet. Once visitors start submitting responses, this dashboard will update automatically.")
    st.stop()

# =========================
# BASIC METRICS
# =========================
st.subheader("Key Metrics")
st.write(f"Total responses: {len(df)}")

# Age distribution
st.write("Respondents by age group:")
age_counts = df['age'].value_counts()
if not age_counts.empty:
    st.bar_chart(age_counts)
else:
    st.info("No age data available yet.")

# Gender distribution
st.write("Respondents by gender:")
gender_counts = df['gender'].value_counts()
if not gender_counts.empty:
    st.bar_chart(gender_counts)
else:
    st.info("No gender data available yet.")

# =========================
# AWARENESS
# =========================
st.subheader("Awareness of the Museum")
awareness_counts = df["awareness"].value_counts()
if not awareness_counts.empty:
    fig1, ax1 = plt.subplots(figsize=(8,5))
    sns.barplot(x=awareness_counts.index, y=awareness_counts.values, ax=ax1, palette="Blues_d")
    ax1.set_ylabel("Number of respondents")
    ax1.set_xlabel("Awareness level")
    ax1.set_title("Awareness of the Utah's Ethnic and Mining Museum of Magna")
    plt.xticks(rotation=30)
    st.pyplot(fig1)

    not_aware = awareness_counts.get("No, I wasn’t aware of it", 0)
    awareness_pct = not_aware / len(df)
    if awareness_pct > 0.2:
        st.info(f"{not_aware} respondents ({awareness_pct*100:.0f}%) were not aware of the museum. Recommendation: Increase local outreach and social media campaigns.")
    elif awareness_pct < 0.05:
        st.success("Awareness is very high. Continue current outreach strategies.")
    else:
        st.write("Awareness is moderate. Consider targeted campaigns for those unaware.")
else:
    st.info("No awareness data yet.")

# =========================
# VISIT LIKELIHOOD
# =========================
st.subheader("Likelihood of Visiting")
likelihood_counts = df["visit_likelihood"].value_counts()
if not likelihood_counts.empty:
    fig2, ax2 = plt.subplots(figsize=(8,5))
    sns.barplot(x=likelihood_counts.index, y=likelihood_counts.values, ax=ax2, palette="Greens_d")
    ax2.set_ylabel("Number of respondents")
    ax2.set_xlabel("Likelihood")
    ax2.set_title("Likelihood of Visiting in Next 6 Months")
    plt.xticks(rotation=30)
    st.pyplot(fig2)

    very_likely_pct = likelihood_counts.get("Very likely", 0) / len(df)
    if very_likely_pct > 0.5:
        st.success(f"{very_likely_pct*100:.0f}% of respondents are very likely to visit soon. Plan events and promotions to capture this interest.")
    elif very_likely_pct < 0.2:
        st.warning("Low immediate interest in visiting. Consider targeted promotions or special events.")
    else:
        st.write(f"{very_likely_pct*100:.0f}% are very likely to visit; consider ways to convert 'Somewhat likely' respondents.")
else:
    st.info("No visit likelihood data yet.")

# =========================
# BARRIERS
# =========================
st.subheader("Top Barriers")
df["barriers"] = df["barriers"].fillna("").str.replace(r"\s*,\s*", ",", regex=True)
barriers = df["barriers"].str.get_dummies(sep=",")
if not barriers.empty:
    barrier_counts = barriers.sum().sort_values(ascending=False)
    fig3, ax3 = plt.subplots(figsize=(8,5))
    sns.barplot(x=barrier_counts.index, y=barrier_counts.values, ax=ax3, palette="Reds_d")
    ax3.set_ylabel("Number of mentions")
    ax3.set_xlabel("Barrier")
    ax3.set_title("Most Common Barriers")
    plt.xticks(rotation=45, ha="right")
    st.pyplot(fig3)

    top_barrier = barrier_counts.idxmax()
    top_barrier_pct = barrier_counts.max() / len(df)
    st.write(f"Top barrier: {top_barrier}")
    if top_barrier_pct > 0.3:
        st.info(f"Top barrier affects {top_barrier_pct*100:.0f}% of respondents. Recommendation: Adjust museum hours or address barrier directly.")
else:
    st.info("No barrier data yet.")

# =========================
# MOTIVATORS
# =========================
st.subheader("Top Motivators")
df["motivators"] = df["motivators"].fillna("").str.replace(r"\s*,\s*", ",", regex=True)
motivators = df["motivators"].str.get_dummies(sep=",")
if not motivators.empty:
    motivator_counts = motivators.sum().sort_values(ascending=False)
    fig4, ax4 = plt.subplots(figsize=(8,5))
    sns.barplot(x=motivator_counts.index, y=motivator_counts.values, ax=ax4, palette="Purples_d")
    ax4.set_ylabel("Number of mentions")
    ax4.set_xlabel("Motivator")
    ax4.set_title("Most Common Motivators")
    plt.xticks(rotation=45, ha="right")
    st.pyplot(fig4)

    top_motivator = motivator_counts.idxmax()
    top_motivator_pct = motivator_counts.max() / len(df)
    st.write(f"Top motivator: {top_motivator}")
    if top_motivator_pct > 0.3:
        st.info(f"{top_motivator} motivates {top_motivator_pct*100:.0f}% of respondents. Recommendation: Focus on enhancing this feature in the museum.")
else:
    st.info("No motivator data yet.")

# =========================
# OPEN-ENDED RESPONSES
# =========================
st.subheader("Visitor Comments")
if "comments" in df.columns:
    comments = df["comments"].dropna().tolist()
    if comments:
        for c in comments[:5]:
            st.write("-", c)
        if len(comments) > 5:
            st.info(f"And {len(comments)-5} more comments available.")
    else:
        st.info("No comments yet.")

# =========================
# DYNAMIC SUMMARY
# =========================
st.markdown("---")
st.subheader("Summary & Recommendations")
summary = []

if 'not_aware' in locals():
    if awareness_pct > 0.2:
        summary.append(f"- Awareness is low ({not_aware} respondents). Recommend campaigns to increase awareness.")
    else:
        summary.append("- Awareness is good. Maintain current strategies.")

if 'very_likely_pct' in locals():
    if very_likely_pct > 0.5:
        summary.append(f"- Many respondents ({very_likely_pct*100:.0f}%) are very likely to visit. Plan events and promotions to attract them.")
    else:
        summary.append("- Consider targeted outreach to increase visit likelihood.")

if 'top_barrier' in locals():
    summary.append(f"- Top barrier: {top_barrier} ({top_barrier_pct*100:.0f}% affected). Consider actions to reduce this obstacle.")

if 'top_motivator' in locals():
    summary.append(f"- Top motivator: {top_motivator} ({top_motivator_pct*100:.0f}% of respondents). Consider enhancing this feature to attract visitors.")

for line in summary:
    st.markdown(line)