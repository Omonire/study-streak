# study-streak

A tiny CLI to log study sessions and keep your streak alive.

Built for **Challenge 009 – Git & GitHub Workflow** (Dev-tempo-dot).

## Usage

```bash
# Log a session
python streak.py log "Studied CSc 101 for 2 hours"

# Check your streak
python streak.py status
```

Sessions are saved to `sessions.json` next to the script.

## How to run

Requires Python 3.8+ (standard library only — no installs).

```bash
git clone https://github.com/Omonire/study-streak.git
cd study-streak
python streak.py log "First session"
python streak.py status
```

## Challenge info

- **Track:** 4 – Git & GitHub Workflow
- **Author:** [@omonire](https://github.com/Omonire)
- **Commits:** see the git history — each one is a meaningful step

BUILD. TEST. SECURE. IMPROVE. REPEAT.
