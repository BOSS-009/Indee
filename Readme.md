# Indee FYC Platform Automation 🎬

This repository contains a Python Selenium automation script designed to automate interactions on the [Indee Demo FYC Platform](https://indeedemo-fyc.watch.indee.tv/).

---

## ✅ Automated Workflow

The script performs the following steps:

1. Logs in to the platform using the provided PIN
2. Navigates to the **"Test Automation Project"**
3. Plays the video and lets it run briefly
4. Pauses the video
5. Resumes playback using the **"Continue Watching"** button (if available)
6. Exits the video project
7. Logs out from the platform

---

## 🛠️ Tech Stack

- **Python 3.7+**
- **Selenium WebDriver**
- **WebDriver Manager** (for auto-handling ChromeDriver)

---

## 💻 How to Run the Script

### 1. Install Required Libraries
```bash
pip install selenium webdriver-manager
python automation.py
