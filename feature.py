from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import GridSearchCV

iris=load_iris()
x=iris.data
y=iris.target



param={
    'n_estimators':[50,60,100],
    'max_depth':[2, 4, 6 ]
}
grid=GridSearchCV(
    RandomForestClassifier(),
    param_grid=param,
    cv=5)

grid.fit(x,y)
print(grid.best_params_,grid.best_score_)