from sklearn.utils.estimator_checks import parametrize_with_checks
from skrules import SkopeRules
from skrules.datasets import load_credit_data


@parametrize_with_checks([SkopeRules()])
def test_sklearn_compatible_estimator(estimator, check):
    check(estimator)


def test_load_credit_data():
    assert load_credit_data().data.shape[0] == 30000
