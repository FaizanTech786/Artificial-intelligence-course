from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import RandomizedSearchCV

iris=load_iris()
x=iris.data
y=iris.target



param={
    'n_estimators':[50,60,100],
    'max_depth':[2, 4, 6 ]
}
grid=RandomizedSearchCV(
    RandomForestClassifier(),
    param,
    cv=5,
    n_iter=5)

grid.fit(x,y)
print(grid.best_params_)
print(grid.best_score_)
