# AI Personal Study Tracker

An intelligent study planning and tracking application built using **Python**, **Streamlit**, **SQLite**, and **Machine Learning**. The application helps students organize their study schedule, track daily study sessions, monitor progress, and generate personalized study plans based on available study time and target exam score.

---

## Overview

The AI Personal Study Tracker assists students in planning and managing their studies efficiently.

The application allows users to:

* Create personalized study schedules
* Track daily study sessions
* Maintain study streaks
* View study analytics through interactive dashboards
* Generate study techniques for different subjects
* Estimate expected academic performance using a Machine Learning model

---

## Features

### Study Planner

* Enter available study hours
* Set a target exam score
* Choose study start time
* Enter any subjects (one per line)
* Automatically generates:

  * Subject-wise timetable
  * Study duration
  * Break schedule
  * Revision session
  * Recommended study technique for each subject

### Study Tracker

* Log study sessions
* Record:

  * Date
  * Start Time
  * End Time
  * Subject
  * Study Technique
* Automatically calculates session duration

### Dashboard

Visualize study progress using interactive charts:

* Total Study Hours
* Total Study Sessions
* Current Study Streak
* Study Hours by Subject
* Daily Study Trend
* Weekly Study Summary

### Performance Forecast

Uses a trained **Random Forest Regression** model to estimate expected exam performance based on study hours.

---

# Project Structure

```
## Project Structure

```text
AI-Personal-Study-Tracker/
│
├── app/
│   └── streamlit_app.py
│
├── data/
│   ├── transactions.csv
│   └── study.db
│
├── datasets/
│   ├── StudentPerformanceFactors.csv
│   └── student_performance.csv
│
├── models/
│   ├── ai_coach.joblib
│
├── src/
│   ├── generate_sample.py
│   ├── train_ai_coach.py
│   └── utils.py
│
├── README.md
└── requirements.txt
```

```

---

# Technologies Used

| Component        | Technology   |
| ---------------- | ------------ |
| Frontend         | Streamlit    |
| Backend          | Python       |
| Database         | SQLite       |
| Machine Learning | Scikit-learn |
| Data Analysis    | Pandas       |
| Model Storage    | Joblib       |

---

# Machine Learning

The application uses a **Random Forest Regressor** to estimate expected exam performance.

### Input Features

* Hours Studied

### Output

* Predicted Exam Score

The model is trained using the **StudentPerformanceFactors** dataset.

---

# Study Planner Logic

The planner automatically:

* Calculates total available study time
* Allocates study time across subjects
* Inserts breaks between sessions
* Adds a revision session
* Suggests appropriate study techniques such as:

  * Active Recall
  * Practice Questions
  * Flashcards
  * Coding Practice
  * Problem Solving
  * Pomodoro

---

# Database

Study sessions are stored locally using **SQLite**.

Each session contains:

* Date
* Start Time
* End Time
* Duration
* Subject
* Study Technique

---

# Installation

Clone the repository

```bash
git clone <repository-url>
```

Create a virtual environment

```bash
python -m venv venv
```

Activate the environment

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Train the Machine Learning model

```bash
python src/train_ai_coach.py
```

Run the application

```bash
streamlit run app\streamlit_app.py
```
# Future Enhancements

* User authentication
* Cloud database integration
* Reminder notifications
* Performance improvement recommendations
* Weekly downloadable study reports



