### Date: 2026-12-11 | Session Goal: Set up GitHub repository and virtual environment
- **Commands / Concepts Learned:**
  - `git config --global`: Linked local Git commits to my GitHub username and email.
  - `python3 -m venv venv` & `source venv/bin/activate`: Created and activated an isolated Python environment for this project.
  - `mkdir -p` & `touch`: Created modular `src/`, `data/`, and `notebooks/` folders from the Linux terminal.
- **Errors I Hit & How I Fixed Them:**
  - *Error:* Ran `Git: Clone` inside the bash terminal (`command not found`) and accidentally opened my `dsa` folder earlier.
  - *Fix:* Closed the `dsa` folder, used VS Code's **Clone Git Repository...** UI button, and placed the repo inside `~/projects/`.
- **Next Step:** Install `pandas` and `scikit-learn` and write `src/data_loader.py`.