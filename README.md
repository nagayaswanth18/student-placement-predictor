# Student Placement Predictor

An end-to-end Machine Learning web application that predicts whether an MBA candidate will get placed during campus recruitment using a Scikit-Learn `ColumnTransformer` + `LogisticRegression` pipeline and a Streamlit interface.

## Project Structure
- `data/placement.csv`: Campus recruitment dataset (215 records)
- `src/data_loader.py`: Modular CSV loader and dataset inspection script
- `src/train.py`: Preprocessing pipeline, model training, evaluation metrics, and model serialization
- `models/placement_model.joblib`: Trained Scikit-Learn pipeline
- `app.py`: Interactive Streamlit web app for live placement predictions

## How to Run Locally
1. Create and activate a virtual environment: `python3 -m venv venv && source venv/bin/activate`
2. Install dependencies: `pip install -r requirements.txt`
3. Train and save the model: `python3 -m src.train`
4. Launch the web app: `streamlit run app.py`