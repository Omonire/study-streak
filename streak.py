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
    else:
        print(f"Unknown command: {command}")
        print("Usage: python streak.py log <note> | status")
        sys.exit(1)


if __name__ == "__main__":
    main()
