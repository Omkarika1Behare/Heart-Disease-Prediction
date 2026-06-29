import pandas as pd
import joblib
from  sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

#Load Clean Dataset
df=pd.read_csv("heart_cleaned.csv")

#Select Features and Target
X=df.drop("target",axis=1)
y=df["target"]

#Split dataset
X_train,X_test,y_train,y_test=train_test_split(
    X,y,test_size=0.2,random_state=42
)

#Train Logistic Regression
logistic_model=LogisticRegression(max_iter=1000)
logistic_model.fit(X_train,y_train)
joblib.dump(logistic_model,"logistic_model.pkl")

#Train Decision Tree
tree_model=DecisionTreeClassifier(random_state=42)
tree_model.fit(X_train,y_train)
joblib.dump(tree_model,"tree_model.pkl")

#Train Random Forest
forest_model=RandomForestClassifier(random_state=42)
forest_model.fit(X_train,y_train)
joblib.dump(forest_model,"forest_model.pkl")

#Predictions
logistic_pred=logistic_model.predict(X_test)
tree_pred=tree_model.predict(X_test)
forest_pred=forest_model.predict(X_test)

#Accuracy
print("Logistic Regression Accuracy:",accuracy_score(y_test,logistic_pred))
print("Decision Tree Accuracy:",accuracy_score(y_test,tree_pred))
print("Random Forest Accuracy:",accuracy_score(y_test,forest_pred))