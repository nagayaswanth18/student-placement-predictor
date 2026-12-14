import numpy as np 
import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from src.data_loader import load_placement_data
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.metrics import confusion_matrix,classification_report,accuracy_score

df = load_placement_data("data/placement.csv") 


X = df.drop(columns=["sl_no", "salary", "status"])
y = df['status'].map({'Placed' : 1, 'Not Placed' : 0})

X_train,X_test,y_train,y_test = train_test_split(X,y,test_size = 0.2,random_state = 42,stratify = y)

print("Training set shape :", X_train.shape)
print("Test set shape :", X_test.shape)

cat_cols = X.select_dtypes(include=["object", "string", "category"]).columns.tolist()
num_cols = X.select_dtypes(include=np.number).columns.tolist()

print(len(cat_cols), "categorical columns:", cat_cols)
print(len(num_cols), "numeric columns:", num_cols)

preprocessor = ColumnTransformer(transformers=[("nums",StandardScaler(),num_cols),
                                               ("cats", OneHotEncoder(handle_unknown = "ignore"),cat_cols)],
                                               remainder = 'passthrough')
X_train_transformed = preprocessor.fit_transform(X_train)
print("transformed shape ", X_train_transformed.shape)

model = Pipeline(steps = [("preprocessor",preprocessor),
                          ("classifier",LogisticRegression(max_iter = 1000,random_state = 42)),])

model.fit(X_train,y_train)
print("model trained suceesfully\n")

joblib.dump(model,"models/placement_model.joblib")
print("model saved succeefully to models/placement_model.joblib\n")

y_pred = model.predict(X_test)
print("Confusion Matrix : \n ",confusion_matrix(y_test,y_pred))
print("\n classifiaction report :  \n",classification_report(y_test,y_pred,target_names=['Not placed','Placed']))
print("\n accuracy score : ",round(accuracy_score(y_test,y_pred),4))
      