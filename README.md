# Week Number

A minimal macOS menu bar app that shows the current ISO week number (e.g. **W18**) in your status bar at all times.

---

## Requirements

- macOS
- [UV](https://docs.astral.sh/uv/) package manager

---

## Run manually (one-off)

```bash
cd "Week-number"
uv run week-number
```

---

## Run automatically at login (LaunchAgent)

A LaunchAgent is already configured at:

```
~/Library/LaunchAgents/com.markwekking.week-number.plist
```

It starts the app at every login and restarts it automatically if it crashes.

### Start

```bash
launchctl bootstrap gui/$(id -u) ~/Library/LaunchAgents/com.markwekking.week-number.plist
```

### Stop (current session only)

```bash
launchctl bootout gui/$(id -u) ~/Library/LaunchAgents/com.markwekking.week-number.plist
```

This stops the app until the next login. The plist file stays in place, so it will start again on next login.

### Disable permanently

```bash
launchctl bootout gui/$(id -u) ~/Library/LaunchAgents/com.markwekking.week-number.plist
rm ~/Library/LaunchAgents/com.markwekking.week-number.plist
```

### Check status

```bash
launchctl print gui/$(id -u)/com.markwekking.week-number
```

Look for `state = running` to confirm it is active.

---

## Reposition in the menu bar

Hold `⌘` and drag the **W18** icon to any position in the menu bar. macOS remembers the position across restarts.

---

## Project structure

```
Week-number/
├── pyproject.toml                          — UV project config and dependencies
├── uv.lock                                 — locked dependency versions
├── .venv/                                  — virtual environment (managed by UV)
├── week_number/
│   ├── __init__.py
│   └── app.py                              — menu bar app
└── ~/Library/LaunchAgents/
    └── com.markwekking.week-number.plist   — LaunchAgent (auto-start at login)
```
