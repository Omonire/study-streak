#!/usr/bin/env python3
"""study-streak: log study sessions and keep a daily streak."""

import json
import sys
from datetime import date, datetime
from pathlib import Path

SESSIONS_FILE = Path(__file__).parent / "sessions.json"


def load_sessions():
    if not SESSIONS_FILE.exists():
        return []
    return json.loads(SESSIONS_FILE.read_text(encoding="utf-8"))


def save_sessions(sessions):
    SESSIONS_FILE.write_text(
        json.dumps(sessions, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )


def log_session(note):
    sessions = load_sessions()
    sessions.append(
        {
            "date": date.today().isoformat(),
            "at": datetime.now().isoformat(timespec="seconds"),
            "note": note,
        }
    )
    save_sessions(sessions)
    print(f"Logged: {note}")


def compute_streak(sessions):
    """Consecutive days ending today (or yesterday if today is empty)."""
    if not sessions:
        return 0

    days = sorted({date.fromisoformat(s["date"]) for s in sessions}, reverse=True)
    today = date.today()

    if days[0] == today:
        streak = 1
        cursor = today
    elif days[0] == date.fromordinal(today.toordinal() - 1):
        streak = 1
        cursor = days[0]
    else:
        return 0

    for day in days[1:]:
        if day == date.fromordinal(cursor.toordinal() - 1):
            streak += 1
            cursor = day
        else:
            break
    return streak


def show_status():
    sessions = load_sessions()
    streak = compute_streak(sessions)
    today = date.today().isoformat()
    today_count = sum(1 for s in sessions if s["date"] == today)

    print(f"Total sessions : {len(sessions)}")
    print(f"Today          : {today_count}")
    print(f"Current streak : {streak} day(s)")

    if sessions:
        last = sessions[-1]
        print(f"Last note      : {last['note']} ({last['date']})")


def main():
    if len(sys.argv) < 2:
        print("Usage: python streak.py log <note> | status")
        sys.exit(1)

    command = sys.argv[1]

    if command == "log":
        if len(sys.argv) < 3:
            print("Usage: python streak.py log <note>")
            sys.exit(1)
        log_session(" ".join(sys.argv[2:]))
    elif command == "status":
        show_status()
    else:
        print(f"Unknown command: {command}")
        print("Usage: python streak.py log <note> | status")
        sys.exit(1)


if __name__ == "__main__":
    main()
