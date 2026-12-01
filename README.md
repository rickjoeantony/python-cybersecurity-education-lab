# 🛡️ Python Cybersecurity Education Lab

> **⚠️ DISCLAIMER: This project is strictly for educational purposes only.**
> All code here is designed to teach how keyloggers, screen capture, and email exfiltration work at a technical level — so you can understand, detect, and defend against them. Never use these techniques on systems you do not own or have explicit written permission to test.

---

## 📚 What You'll Learn

| Module | File | Concept Taught |
|--------|------|----------------|
| 🎹 Keylogger | `keylogger1.py` | Keyboard event interception via `pynput` |
| 📸 Screen Capture | `clean.py` | Taking screenshots silently with `pyautogui` |
| 📷 Webcam Snap | `clean.py` | Webcam capture with `OpenCV` |
| 📧 Email Exfiltration | `keylogger1.py` / `clean.py` | Sending data via SMTP + SSL |
| 🎮 Pygame Defense Game | `game.py` | Building a space shooter to understand event loops |
| 🤖 Personal AI | `my personal ai.py` | Simple AI assistant integration |
| 🔐 Password Manager | `password deploy.py` | Secure credential handling |
| 📊 Presentation Generator | `steal.py` | Auto-generating PPTX with Python |

---

## 🗺️ System Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                        🔴 KEYLOGGER EDUCATION MODULE                            │
│                     (How Attackers Work — Defensive Study)                       │
└───────────────────────────────────┬─────────────────────────────────────────────┘
                                    │
                    ┌───────────────▼───────────────┐
                    │      🖥️  TARGET SYSTEM          │
                    │  (Simulated / Your Own PC Only) │
                    └───────────────┬───────────────┘
                                    │
        ┌───────────────────────────┼────────────────────────────┐
        │                           │                            │
        ▼                           ▼                            ▼
┌──────────────┐          ┌──────────────────┐         ┌──────────────────┐
│  ⌨️ Keyboard  │          │  🖥️ Screen        │         │  📷 Webcam       │
│   Listener   │          │   Capture        │         │   Snapshot       │
│  (pynput)    │          │  (pyautogui)     │         │  (OpenCV / cv2)  │
└──────┬───────┘          └────────┬─────────┘         └────────┬─────────┘
       │                           │                            │
       ▼                           ▼                            ▼
┌──────────────┐          ┌──────────────────┐         ┌──────────────────┐
│  keylog.txt  │          │ logopening.png   │         │  camera.png      │
│  (raw log)   │          │ (screenshot)     │         │  (snapshot)      │
└──────┬───────┘          └────────┬─────────┘         └────────┬─────────┘
       │                           │                            │
       └────────────────┬──────────┘────────────────────────────┘
                        │
                        ▼
            ┌───────────────────────┐
            │  📧 Email Exfiltration │
            │  smtplib + ssl        │
            │  Gmail SMTP :465      │
            └───────────┬───────────┘
                        │
                        ▼
            ┌───────────────────────┐
            │  📬 Attacker Inbox     │
            │  (Simulated Receiver) │
            └───────────────────────┘
```

---

## 🔄 Keylogger Flow (Step-by-Step)

```
START
  │
  ├──► 📸 Take Screenshot  ──────────────────► logopening.png
  │
  ├──► 📷 Capture Webcam Frame ──────────────► camera.png
  │
  ├──► ⌨️  Start Keyboard Listener (pynput)
  │        │
  │        ├── Key Pressed?
  │        │     ├── Printable char → write to keylog.txt
  │        │     ├── SPACE         → write " "
  │        │     ├── ENTER         → write "\n"
  │        │     ├── BACKSPACE     → write "[backspace]"
  │        │     └── Special keys  → ignored / labelled
  │        │
  │        └── Listener runs until process killed
  │
  └──► 📧 Email all files via SMTP/SSL
            └── keylog.txt + logopening.png + camera.png → Inbox
```

---

## 🛡️ Defensive Takeaways

Understanding HOW keyloggers work lets you defend against them:

| Attack Vector | Detection / Defense |
|--------------|---------------------|
| `pynput` keyboard hook | Anti-cheat / EDR process monitoring |
| `pyautogui` screenshot | Display server audit logs (X11 / Wayland) |
| OpenCV webcam access | OS-level webcam indicator (LED) stays on |
| SMTP email exfil | Outbound SMTP firewall rules, DLP tools |
| Running as background process | Process list monitoring, Task Manager |
| Compiled with PyInstaller | Static AV signature + sandbox detonation |

---

## 🎮 Bonus: Pygame Avengers Shooter

`game.py` — A fully functional top-down space shooter used to teach:
- **Pygame event loops** (the same concept that powers GUI apps)
- **Sprite groups and collision detection**
- **Object-Oriented Programming** in Python

```
Controls:
  Arrow Keys → Move Iron Man
  SPACE      → Fire repulsor beam
  
Enemies fall from the top — shoot them before they reach you!
```

---

## 📂 Project Structure

```
keylogger/
├── keylogger1.py          # Core keylogger with email (educational)
├── clean.py               # Clean version: screenshot + webcam + email
├── steal.py               # PPTX auto-generator (python-pptx demo)
├── game.py                # Pygame Avengers shooter
├── my personal ai.py      # Simple AI assistant
├── password deploy.py     # Password manager demo
├── exam.py                # Practice script
├── img.py                 # Image utility
├── tmr.py                 # Timer utility
├── spiderman_4k.py        # Wallpaper script
├── index.html             # Web UI demo
├── exclusive.html         # HTML experiment
├── super.html             # HTML experiment
├── setup.py               # Build configuration
└── README.md              # You are here 📍
```

---

## ⚙️ Requirements

```bash
pip install pynput pyautogui opencv-python python-pptx pygame
```

> Python 3.10+ recommended

---

## 🔐 Environment Variables (for email module)

Never hardcode credentials. Use environment variables:

```bash
# Windows PowerShell
$env:SENDER_EMAIL   = "your_email@gmail.com"
$env:APP_PASSWORD   = "your_app_password"   # Gmail App Password (not main password)
$env:RECEIVER_EMAIL = "receiver@gmail.com"
```

> **Get a Gmail App Password:** Google Account → Security → 2-Step Verification → App Passwords

---

## 🗺️ Roadmap

### 🎓 Student Learning Path

Follow this progression to go from Python fundamentals to understanding and defending against endpoint monitoring techniques:

1. **Phase 1 — Python & Event Loops**
   - Build familiarity with event-driven programming, loops, and state management in `game.py`.
   - Practice handling user input and structured outputs with `password deploy.py` and `steal.py`.
2. **Phase 2 — Endpoint Capture Mechanics**
   - Study how webcam frames are captured with OpenCV in `img.py` and `clean.py`.
   - Examine keyboard hook listeners (`pynput`) and silent screen capture (`pyautogui`) in `keylogger1.py` and `clean.py`.
3. **Phase 3 — Exfiltration & Network Channels**
   - Understand how captured artifacts (`keylog.txt`, `logopening.png`, `camera.png`) are packaged and sent over SMTP/SSL.
   - Practice configuring secrets safely via environment variables instead of hardcoded credentials.
4. **Phase 4 — Detection & Defense**
   - Map each technique in the **Defensive Takeaways** table to real-world controls (EDR hooks, outbound SMTP firewall rules, webcam hardware indicators, and process monitoring).

---

### 🛠️ Repository & Feature Roadmap

- [x] **Repo Cleanup:** Remove empty, broken, and placeholder scripts (`spiderman_4k.py`, `exam.py`, `tmr.py`, `setup.py`)
- [ ] **Project Structure & Docs:** Sync the Project Structure tree in `README.md` with the active files and add a `requirements.txt`
- [ ] **Credential & Code Hygiene:** Ensure all email/credential examples strictly use environment variables (`.env.example`) and add input validation/error handling across scripts
- [ ] **Modularization:** Reorganize scripts into clear folders (`labs/`, `defenses/`, `demos/`) with per-module docstrings and usage guides
- [ ] **Defensive Lab Exercises:** Add companion detection scripts (e.g., outbound SMTP monitor, active keyboard-hook / process auditor) for hands-on blue-team practice
- [ ] **Testing & CI:** Add unit tests for non-hardware utilities and GitHub Actions linting (`ruff` / `flake8`)

---

## 👨‍💻 Author

**Rick Joe Antony**
- GitHub: [@rickjoeantony](https://github.com/rickjoeantony)

---

## 📄 License

This project is licensed under the MIT License — educational use only.

> 🚨 **LEGAL NOTICE:** Deploying keyloggers or any form of spyware on systems without explicit consent is **illegal** under the Computer Fraud and Abuse Act (CFAA), IT Act 2000 (India), and equivalent laws worldwide. This repo exists solely for learning how to defend systems.
