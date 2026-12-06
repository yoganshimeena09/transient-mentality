import streamlit as st
import pandas as pd
from datetime import date, timedelta
from database import init_db, register_user, login_user, add_habit_log, get_habit_logs, add_mood_log, get_mood_logs, get_user_stats
from assistant import get_bot_reply
from analytics import habit_summary, plot_habit_trend, plot_mood_trend

st.set_page_config(page_title="Transient Mentality", page_icon="🌱", layout="wide")
init_db()

st.markdown("""
<style>
.main {background-color:#f7f9fc;}
.block-container {padding-top:1.5rem;}
.hero {padding:1.4rem;border-radius:18px;background:linear-gradient(120deg,#dff5ed,#e9efff);}
.small-note {color:#64748b;font-size:0.9rem;}
</style>
""", unsafe_allow_html=True)

if "user" not in st.session_state:
    st.session_state.user = None

def auth_screen():
    st.title("🌱 Transient Mentality")
    st.caption("A supportive space for healthier habits, stress awareness and personal progress.")
    left, right = st.columns(2)
    with left:
        st.subheader("Login")
        email = st.text_input("Email", key="login_email")
        password = st.text_input("Password", type="password", key="login_password")
        if st.button("Login", use_container_width=True):
            user = login_user(email, password)
            if user:
                st.session_state.user = user
                st.rerun()
            else:
                st.error("Invalid email or password.")
    with right:
        st.subheader("Create account")
        name = st.text_input("Your name", key="reg_name")
        new_email = st.text_input("Email address", key="reg_email")
        new_password = st.text_input("Create password", type="password", key="reg_password")
        if st.button("Register", use_container_width=True):
            message = register_user(name, new_email, new_password)
            if message == "success":
                st.success("Account created. You can now log in.")
            else:
                st.error(message)
    st.info("Your entries are stored locally in an SQLite database on this computer. Use a private device and do not enter highly sensitive information.")

if not st.session_state.user:
    auth_screen()
    st.stop()

user = st.session_state.user
with st.sidebar:
    st.title("🌱 Transient Mentality")
    st.write(f"Welcome, **{user['name']}**")
    page = st.radio("Navigate", ["Dashboard", "Habit Tracker", "Mood Tracker", "AI Support Chat", "Learning Corner", "My Progress"])
    st.divider()
    if st.button("Logout", use_container_width=True):
        st.session_state.user = None
        st.rerun()

if page == "Dashboard":
    st.markdown('<div class="hero"><h1>Small steps. Healthier days.</h1><p>Track habits, notice patterns and build a support routine at your own pace.</p></div>', unsafe_allow_html=True)
    logs = get_habit_logs(user["id"])
    moods = get_mood_logs(user["id"])
    stats = get_user_stats(user["id"])
    a,b,c = st.columns(3)
    a.metric("Habit entries", stats["habit_entries"])
    b.metric("Mood check-ins", stats["mood_entries"])
    c.metric("Days with activity", stats["active_days"])
    st.subheader("Start here")
    x,y,z = st.columns(3)
    x.info("**Track habits**\n\nRecord daily cigarette and alcohol counts.")
    y.info("**Check your mood**\n\nRecord stress and mood levels.")
    z.info("**Get support**\n\nExplore coping ideas with the support chatbot.")
    st.warning("This app is for education and self-monitoring. It does not diagnose, treat, or replace a qualified healthcare professional.")

elif page == "Habit Tracker":
    st.title("📊 Daily Habit Tracker")
    st.write("Record your daily cigarette count and alcoholic drinks. Enter zero if you did not consume either.")
    with st.form("habit_form"):
        log_date = st.date_input("Date", value=date.today())
        cigarettes = st.number_input("Cigarettes today", min_value=0, max_value=200, value=0, step=1)
        drinks = st.number_input("Alcoholic drinks today", min_value=0, max_value=50, value=0, step=1)
        trigger = st.selectbox("Main trigger (optional)", ["None / not sure", "Stress", "Peer pressure", "Social event", "Boredom", "Habit / routine", "Other"])
        note = st.text_area("Optional note (avoid private or identifying details)")
        submitted = st.form_submit_button("Save daily entry")
        if submitted:
            add_habit_log(user["id"], str(log_date), int(cigarettes), int(drinks), trigger, note)
            st.success("Entry saved.")
    df = get_habit_logs(user["id"])
    if not df.empty:
        st.subheader("Recent entries")
        st.dataframe(df.sort_values("log_date", ascending=False).head(15), use_container_width=True, hide_index=True)
        st.plotly_chart(plot_habit_trend(df), use_container_width=True)
    else:
        st.info("No habit entries yet. Add your first entry above.")

elif page == "Mood Tracker":
    st.title("💙 Mood & Stress Check-in")
    with st.form("mood_form"):
        mood_date = st.date_input("Check-in date", value=date.today())
        mood = st.select_slider("How is your mood?", options=["Very low", "Low", "Okay", "Good", "Very good"], value="Okay")
        stress = st.slider("Stress level", 1, 10, 5)
        coping = st.selectbox("What helped today?", ["Nothing yet", "Talking to someone", "Walking / exercise", "Music / creative activity", "Breathing / mindfulness", "Rest / sleep", "Other"])
        submitted = st.form_submit_button("Save mood check-in")
        if submitted:
            add_mood_log(user["id"], str(mood_date), mood, stress, coping)
            st.success("Mood check-in saved.")
    mood_df = get_mood_logs(user["id"])
    if not mood_df.empty:
        st.subheader("Your mood history")
        st.dataframe(mood_df.sort_values("log_date", ascending=False).head(15), use_container_width=True, hide_index=True)
        st.plotly_chart(plot_mood_trend(mood_df), use_container_width=True)
    else:
        st.info("Your mood history will appear here after your first check-in.")

elif page == "AI Support Chat":
    st.title("🤖 Wellness Support Chat")
    st.caption("Ask for general coping ideas, habit-change tips or ways to handle social pressure.")
    if "chat" not in st.session_state:
        st.session_state.chat = [{"role":"assistant","content":"Hello! I can share general wellness ideas. What would you like support with today?"}]
    for msg in st.session_state.chat:
        with st.chat_message(msg["role"]):
            st.write(msg["content"])
    prompt = st.chat_input("Type your message...")
    if prompt:
        st.session_state.chat.append({"role":"user","content":prompt})
        reply = get_bot_reply(prompt)
        st.session_state.chat.append({"role":"assistant","content":reply})
        st.rerun()
    if st.button("Clear conversation"):
        st.session_state.chat = []
        st.rerun()
    st.caption("The starter chatbot uses simple keyword-based NLP. It is not a therapist or emergency service.")

elif page == "Learning Corner":
    st.title("📚 Learning Corner")
    st.write("Short educational material inspired by the Transient Mentality project report.")
    with st.expander("Understanding triggers"):
        st.write("A trigger is a situation, feeling or social setting that may increase an urge. Examples include stress, boredom, peer pressure and familiar routines. Noticing patterns can help you plan a safer response.")
    with st.expander("Try a simple stress reset"):
        st.write("Pause for a moment, breathe slowly, notice five things around you, and consider contacting someone you trust. Choose an activity that feels safe and manageable.")
    with st.expander("Handling peer pressure"):
        st.write("Prepare a short response such as: 'No thanks, I'm taking a break.' Move to a supportive setting or contact a trusted person if you feel pressured.")
    with st.expander("Build a support network"):
        st.write("A trusted friend, family member, counsellor or healthcare professional can help you make a realistic plan and stay connected.")
    st.info("For persistent stress, withdrawal symptoms, or difficulty reducing substance use, seek guidance from a qualified healthcare professional.")

elif page == "My Progress":
    st.title("🏆 My Progress")
    habits = get_habit_logs(user["id"])
    moods = get_mood_logs(user["id"])
    if habits.empty and moods.empty:
        st.info("Start by adding a habit entry or mood check-in.")
    else:
        summary = habit_summary(habits)
        p,q,r = st.columns(3)
        p.metric("Total cigarettes recorded", summary["cigarettes"])
        q.metric("Total drinks recorded", summary["drinks"])
        r.metric("Habit tracking days", summary["days"])
        if not habits.empty:
            st.plotly_chart(plot_habit_trend(habits), use_container_width=True)
        if not moods.empty:
            st.plotly_chart(plot_mood_trend(moods), use_container_width=True)
        st.write("**A helpful way to measure progress:** look for patterns over time, celebrate small changes, and avoid judging yourself based on one difficult day.")
