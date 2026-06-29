from __future__ import annotations
import sys
from pathlib import Path
from datetime import datetime, timedelta
import joblib
import sqlite3
import pandas as pd
import streamlit as st
from datetime import datetime, timedelta
import plotly.express as px
model = joblib.load("models/ai_coach.joblib")
sys.path.append(str(Path(__file__).resolve().parents[1] / 'src'))
from utils import ensure_schema, insert_session
DB_PATH=Path(__file__).resolve().parents[1]/'data'/'study.db'
SCHEMA_PATH=Path(__file__).resolve().parents[1]/'sql'/'schema.sql'
AI_MODEL_PATH = Path(__file__).resolve().parents[1] / "models" / "ai_coach.joblib"
st.set_page_config(page_title='StudySprint', page_icon='📚', layout='wide')
st.title('StudySprint')
CFG={'displayModeBar':True,'responsive':True}
@st.cache_data(show_spinner=False)
def load_df()->pd.DataFrame:
    if not DB_PATH.exists(): return pd.DataFrame()
    con=sqlite3.connect(DB_PATH)
    try: df = pd.read_sql_query('SELECT * FROM study_sessions_clean', con)
    finally: con.close()
    return df
ensure_schema(DB_PATH, SCHEMA_PATH)
with st.sidebar:
    st.header('Add Session')
    with st.form('new_session'):
        date_v=st.date_input('Date')
        start_v=st.time_input('Start time')
        end_v=st.time_input('End time')
        subject_v=st.text_input('Subject')
        technique_v=st.selectbox('Technique', ['Pomodoro','Active Recall','Note-taking','Practice Problems','Spaced Repetition'])
        mood_v = st.slider('Mood (1-5)', 1, 5, 3)
        productivity_v = st.slider('Productivity (1-5)', 1, 5, 3)
        submitted=st.form_submit_button('Save')
    if submitted:
        try:
            insert_session(DB_PATH, {
                'date': date_v.isoformat(),
                'start_time': start_v.strftime('%H:%M'),
                'end_time': end_v.strftime('%H:%M'),
                'subject': subject_v,
                'technique': technique_v,
                'mood': int(mood_v),
                'productivity': int(productivity_v)
                })
            st.success('Session saved ✅'); st.cache_data.clear()
        except Exception as e: st.error(f'Failed to save session: {e}')
df=load_df()
@st.cache_resource
def load_ai_model():
    return joblib.load(AI_MODEL_PATH)
if df.empty:
    st.info('No data yet. Generate sample data and ingest it, or add sessions using the sidebar.', icon='ℹ️')
else:
    col1,col2,col3=st.columns(3)
    total_min=int(df['duration_min'].sum())
    sessions=len(df)
    
    study_dates = sorted(set(pd.to_datetime(df['date']).dt.date))
    today = datetime.today().date()
    streak = 0
    if study_dates and study_dates[-1] == today:
        streak = 1
        current = today
        i = len(study_dates) - 2
        while i >= 0:
            if (current - study_dates[i]).days == 1:
                streak += 1
                current = study_dates[i]
                i -= 1
            else:
                break
    else:
        streak = 0

    col1.metric('Total Minutes', f'{total_min:,}')
    col2.metric('Sessions', f'{sessions:,}')
    col3.metric('Current Streak', f'{streak} 🔥')
   
    st.divider(); left,right=st.columns(2)
    with left:
        by_date=df.groupby('date',as_index=False).agg(minutes=('duration_min','sum'))
        fig=px.line(by_date,x='date',y='minutes',markers=True,title='Study Minutes Over Time')
        st.plotly_chart(fig, config=CFG)
    with right:
        by_subj = df.groupby('subject', as_index=False).size()
        fig2 = px.bar(by_subj, x='subject', y='size', title='Sessions by Subject')
        st.plotly_chart(fig2, config=CFG)
    st.subheader('All Sessions'); st.dataframe(df.sort_values(['date','start_time']), hide_index=True)

st.divider()
st.header("Study Planner")
with st.form("planner_form"):
    hours_available = st.slider(
        "Hours Available Today",
        1,
        12,
        4
    )
    target_score = st.number_input(
        "Target Exam Score",
        min_value=0,
        max_value=100,
        value=90
    )
    start_time = st.time_input(
        "Study Start Time",
        value=datetime.strptime("08:00 PM", "%I:%M %p").time()
    )
    subject_text = st.text_area(
        "Subjects (one per line)",
        placeholder="Operating Systems\nDBMS\nComputer Networks"
    )
    generate = st.form_submit_button("Generate Plan")

if generate:
    subjects = [
        s.strip()
        for s in subject_text.split("\n")
        if s.strip()
    ]

    if len(subjects) == 0:
        st.warning("Please enter at least one subject.")
        st.stop()
    total_minutes = hours_available * 60
    if target_score >= 90:
        revision = 30
        break_time = 20
    elif target_score >= 75:
        revision = 20
        break_time = 15
    else:
        revision = 10
        break_time = 10
    total_break = break_time * (len(subjects) - 1)
    study_minutes = total_minutes - revision - total_break

    if study_minutes <= 0:
        st.error("Not enough study time.")
        st.stop()
        minimum_time = 45

    if study_minutes < minimum_time * len(subjects):
        minimum_time = study_minutes // len(subjects)

    subject_times = [minimum_time] * len(subjects)

    remaining = study_minutes - (minimum_time * len(subjects))
    i = 0
    while remaining > 0:
        subject_times[i] += 5
        remaining -= 5
        i = (i + 1) % len(subjects)
    techniques = {
        "operating": "Active Recall",
        "os": "Active Recall",
        "dbms": "Practice Questions",
        "database": "Practice Questions",
        "cn": "Flashcards",
        "network": "Flashcards",
        "dsa": "Problem Solving",
        "python": "Coding Practice",
        "java": "Coding Practice",
        "physics": "Practice Problems",
        "math": "Problem Solving"
    }
    st.subheader("Today's Study Plan")
    current = datetime.combine(datetime.today(), start_time)
    for i, subject in enumerate(subjects):

        duration = subject_times[i]
        end = current + timedelta(minutes=duration)
        technique = "Pomodoro"
        for key, value in techniques.items():
            if key in subject.lower():
                technique = value
                break

        hours = duration // 60
        minutes = duration % 60

        if hours > 0:
            duration_text = f"{hours} hr {minutes} min"
        else:
            duration_text = f"{minutes} min"  

        st.markdown(f"### {subject}")
        st.write(f"Time: **{current.strftime('%I:%M %p')} - {end.strftime('%I:%M %p')}**")
        st.write(f"Study Duration: **{duration_text}**")
        st.write(f"Technique: **{technique}**")
        current = end
        if i != len(subjects) - 1:
            break_end = current + timedelta(minutes=break_time)
            st.write(
                f"Break: **{current.strftime('%I:%M %p')} - {break_end.strftime('%I:%M %p')}**"
            )
            current = break_end

    revision_end = current + timedelta(minutes=revision)

    st.markdown("---")
    st.subheader("Revision")
    st.write(f"Time: **{current.strftime('%I:%M %p')} - {revision_end.strftime('%I:%M %p')}**")
    st.write(f"Study Duration: **{revision} min**")

    st.markdown("---")
    st.subheader("Summary")
    st.write(f"Hours Available: **{hours_available} hrs**")
    st.write(f"Subjects Planned: **{len(subjects)}**")
    st.write(f"Target Score: **{target_score}**")