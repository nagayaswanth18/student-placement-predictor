### Date: 2026-12-11 | Session Goal: Set up GitHub repository and virtual environment
- **Commands / Concepts Learned:**
  - `git config --global`: Linked local Git commits to my GitHub username and email.
  - `python3 -m venv venv` & `source venv/bin/activate`: Created and activated an isolated Python environment for this project.
  - `mkdir -p` & `touch`: Created modular `src/`, `data/`, and `notebooks/` folders from the Linux terminal.
- **Errors I Hit & How I Fixed Them:**
  - *Error:* Ran `Git: Clone` inside the bash terminal (`command not found`) and accidentally opened my `dsa` folder earlier.
  - *Fix:* Closed the `dsa` folder, used VS Code's **Clone Git Repository...** UI button, and placed the repo inside `~/projects/`.
- **Next Step:** Install `pandas` and `scikit-learn` and write `src/data_loader.py`.

### Date: 2026-12-11 | Session Goal: Write and run handwritten src/data_loader.py
- **Commands / Concepts Learned:**
  - `pip freeze > requirements.txt`: Saved exact versions of installed libraries (`pandas`, `scikit-learn`) so anyone can recreate this environment.
  - `Path(filepath).exists()` & `FileNotFoundError`: Validated file paths safely before loading data.
  - `if __name__ == "__main__":`: Kept test/inspection execution separate so `load_placement_data` can be imported cleanly into future scripts.
- **Data Insights & Errors Fixed:**
  - *Error:* Fixed an import typo (`parhlib` -> `pathlib`).
  - *Data Finding:* Dataset has 215 rows (148 Placed, 67 Not Placed). The 67 missing values in `salary` belong to unplaced students, so `salary` and `sl_no` must be dropped to prevent data leakage.
- **Next Step:** Commit `data_loader.py` to GitHub and write `src/train.py` using Scikit-Learn pipelines.

### Date: 2026-12-14 | Session Goal: Complete preprocessing, training pipeline, and evaluation in src/train.py
- **Concepts & Sklearn Tools Used:**
  - `ColumnTransformer`: Applied `StandardScaler` to 5 numeric columns and `OneHotEncoder` to 7 categorical columns, expanding features to 21 columns.
  - `Pipeline` & `joblib`: Chained preprocessing with `LogisticRegression` to prevent data leakage and saved the trained model to `models/placement_model.joblib`.
  - `sklearn.metrics`: Evaluated `y_test` vs. `y_pred` using `accuracy_score`, `confusion_matrix`, and `classification_report`.
- **Results:**
  - Test Accuracy: [Paste your printed accuracy here]
- **Next Step:** Watch the Streamlit tutorial, install `streamlit`, and build `app.py`.

### Date: 2026-12-15 | Session Goal: Build and run interactive Streamlit web app (app.py)
- **Concepts & Streamlit Tools Used:**
  - `joblib.load()`: Loaded the saved Scikit-Learn pipeline (`models/placement_model.joblib`) directly into the web app without retraining.
  - `st.selectbox()` & `st.number_input()`: Built validated dropdowns and numeric inputs matching the 12 training features.
  - `model.predict()` & `model.predict_proba()`: Converted user inputs into a single-row `pd.DataFrame` to display live placement predictions and probabilities.
- **Next Step:** Start Sprint 2 (Deep Learning & PyTorch fundamentals) or add feature-importance visualization to the app.