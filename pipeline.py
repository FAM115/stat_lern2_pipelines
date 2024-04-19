from sklearn.pipeline import Pipeline, FeatureUnion
from sklearn.preprocessing import MinMaxScaler, RobustScaler, OneHotEncoder, LabelEncoder
from sklearn.impute import SimpleImputer
from sklearn.tree import DecisionTreeClassifier

from pandas import DataFrame

class FeatureSelector:

    def __init__(self, select_number=True):
        self.select_number = select_number

    def fit(self, X, y=None):
        return self

    def transform(self, X, y=None):

        assert isinstance(X, DataFrame), "X must be pandas.DataFrames"

        if self.select_number:
            return X.select_dtypes(include="number"), y
        return X.select_dtypes(exclude="number"), y

    def fit_transform(self, X, y=None):
        self.fit(X, y)
        return self.transform(X, y)



numeric_pipeline = Pipeline(steps=[
    ("num_filter", FeatureSelector(select_number=True)),
    ("num_imputer", SimpleImputer(strategy="constant", fill_value=-1)),
    ("scaler", RobustScaler())
])

categorical_pipeline = Pipeline(steps=[
    ("cat_filter", FeatureSelector(select_number=False)),
    ("cat_imputer", SimpleImputer(strategy="constant", fill_value="missing")),
    ("encoder", OneHotEncoder(sparse_output=False))
])

full_pipeline = FeatureUnion(transformer_list=[
    ("num_branch", numeric_pipeline),
    ("cat_branch", categorical_pipeline)
])