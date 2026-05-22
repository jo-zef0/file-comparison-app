# 📄 File Comparer Suite

An all-in-one Python utility to instantly compare two files and visualize line-by-line differences. This project includes two flavors: a lightweight **Terminal Tool** with ANSI color highlighting and an interactive, side-by-side **Web Application**.

---

## 📁 Project Structure

* `terminal_tool/` - A quick command-line script that outputs colored text differences directly to your terminal.
* `web_app/` - A sleek, modern browser interface built with Streamlit for side-by-side file analysis.

---

## ✨ Features

* 🎨 **Color-Coded Highlights:** Clear green markers for additions and red markers for deletions.
* 💻 **CLI Tool:** Fast, lightweight, and perfect for quick terminal checks.
* 🔄 **Interactive Web App:** Upload two files and scroll through a side-by-side HTML diff table.
* 📦 **Format Support:** Works with `.txt`, `.py`, `.md`, `.json`, and more.

---

## 🚀 Getting Started

Follow these steps to set up the project locally.

### 1. Clone the Repository
```bash
git clone https://github.com/jo-zef0/file-comparison-app
cd file-comparison-app
```

### 2. Set Up the Virtual Environment
Create and activate your isolated environment to install dependencies:
```bash
# Create environment
python -m venv .venv

# Activate environment
# On Windows:
.venv\Scripts\activate
# On Mac/Linux:
source .venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install streamlit
```

---

## 🛠️ How to Run the Tools

### Option A: Using the Terminal Tool
1. Navigate into the terminal tool directory:
   ```bash
   cd terminal_tool
   ```
2. Open the script and update the file paths at the bottom, or import `compare_files` into your own workflow, then execute:
   ```bash
   python compare_files.py
   ```

### Option B: Using the Web App
1. Navigate into the web app directory:
   ```bash
   cd web_app
   ```
2. Fire up the interactive Streamlit browser application:
   ```bash
   streamlit run app.py
   ```
3. Your browser will automatically open to `http://localhost:8501` where you can drag and drop your files.

---
