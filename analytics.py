import pandas as pd
import plotly.express as px

def habit_summary(df):
    if df.empty:
        return {"cigarettes": 0, "drinks": 0, "days": 0}
    return {
        "cigarettes": int(df["cigarettes"].sum()),
        "drinks": int(df["drinks"].sum()),
        "days": int(df["log_date"].nunique())
    }

def plot_habit_trend(df):
    daily = df.groupby("log_date", as_index=False)[["cigarettes", "drinks"]].sum()
    long = daily.melt(id_vars="log_date", var_name="habit", value_name="count")
    fig = px.line(long, x="log_date", y="count", color="habit", markers=True,
                  title="Daily habit tracking trend", labels={"log_date":"Date","count":"Recorded count","habit":"Habit"})
    return fig

def plot_mood_trend(df):
    daily = df.groupby("log_date", as_index=False)["stress"].mean()
    fig = px.line(daily, x="log_date", y="stress", markers=True,
                  title="Stress level over time", labels={"log_date":"Date","stress":"Stress level (1–10)"})
    fig.update_yaxes(range=[0,10])
    return fig
