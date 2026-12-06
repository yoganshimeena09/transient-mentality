# Transient Mentality

A beginner-friendly Streamlit prototype inspired by the uploaded Transient Mentality project PPT and report. It includes account registration/login, daily cigarette and alcohol habit logging, mood/stress check-ins, charts, educational content and a basic rule-based wellness support chatbot.

## 1. Requirements
- Python 3.10 or newer
- VS Code (recommended)
- Internet connection for installing libraries

## 2. Setup on Windows
Open this project folder in VS Code. Open Terminal and run:

```bash
python -m venv venv
venv\Scripts\activate
python -m pip install -r requirements.txt
```

If `python` does not work, try `py` instead.

## 3. Run the project
```bash
streamlit run app.py
```
The app opens in your browser, usually at `http://localhost:8501`.

## 4. Project structure
```text
transient_mentality_project/
│── app.py
│── database.py
│── assistant.py
│── analytics.py
│── requirements.txt
│── README.md
```

The SQLite database file `transient_mentality.db` is created automatically the first time the app runs.

## 5. How to test
1. Register a new account.
2. Log in.
3. Add a habit entry from Habit Tracker.
4. Add a mood check-in.
5. Open AI Support Chat and ask about stress, peer pressure, smoking or alcohol.
6. Check charts under My Progress.

## 6. Important limitations
- This is an educational prototype, not a medical device or treatment service.
- The chatbot is rule-based keyword matching, not a generative AI model.
- Data is stored locally in SQLite. Do not deploy this version with real sensitive user data without security, privacy and access-control review.
- Do not advise a person with heavy alcohol use to stop suddenly; withdrawal can be dangerous. Encourage medical guidance.
- For a production version, add secure deployment, privacy notices, consent, backups, stronger authentication, professional-reviewed content and a properly evaluated AI model.

## 7. Suggested future improvements
- Add a trained NLP intent classifier.
- Add weekly goal-setting and achievement badges.
- Add CSV export and admin analytics.
- Add a vetted AI API only after adding privacy controls and safety testing.
