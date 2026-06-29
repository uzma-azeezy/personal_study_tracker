from __future__ import annotations

import argparse
import random
import csv

from datetime import datetime, timedelta, date
from pathlib import Path

SUBJECTS = [
    "Math",
    "Physics",
    "Computer Networks",
    "DBMS",
    "DSA",
    "Operating Systems",
    "Java",
    "Python"
]

TECHNIQUES = [
    "Pomodoro",
    "Active Recall",
    "Practice Questions",
    "Flashcards",
    "Problem Solving",
    "Coding Practice"
]


def sample_row(day: date) -> dict:

    start_hour = random.choice([8, 9, 10, 14, 15, 16, 19, 20])

    start_min = random.choice([0, 15, 30, 45])

    duration = random.choice([45, 60, 75, 90])

    start_dt = datetime.combine(
        day,
        datetime.min.time()
    ).replace(
        hour=start_hour,
        minute=start_min
    )

    end_dt = start_dt + timedelta(minutes=duration)

    return {
        "date": day.isoformat(),
        "start_time": start_dt.strftime("%H:%M"),
        "end_time": end_dt.strftime("%H:%M"),
        "subject": random.choice(SUBJECTS),
        "technique": random.choice(TECHNIQUES)
    }


def main():

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--days",
        type=int,
        default=30
    )

    parser.add_argument(
        "--sessions_per_day",
        type=int,
        default=2
    )

    parser.add_argument(
        "--out",
        default="data/sessions.csv"
    )

    args = parser.parse_args()

    rows = []

    start_day = date.today() - timedelta(days=args.days)

    for i in range(args.days):

        current_day = start_day + timedelta(days=i)

        for _ in range(args.sessions_per_day):

            rows.append(sample_row(current_day))

    output = Path(args.out)

    output.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with output.open(
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=[
                "date",
                "start_time",
                "end_time",
                "subject",
                "technique"
            ]
        )

        writer.writeheader()
        writer.writerows(rows)

    print(f"{len(rows)} sample sessions saved to {output}")


if __name__ == "__main__":
    main()