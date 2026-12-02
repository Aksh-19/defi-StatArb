import numpy as np
from src.statistics.multiple_testing import benjamini_hochberg

def test_hand_example():
    # thresholds are .01 .02 .03 .04 .05 for m=5
    assert list(benjamini_hochberg([0.001, 0.009, 0.035, 0.041, 0.60])) == \
           [True, True, False, False, False]

def test_step_up_rescues_earlier_pvalues():
    assert list(benjamini_hochberg([0.004, 0.030, 0.031, 0.032, 0.60])) == \
           [True, True, True, True, False]

def test_matches_statsmodels():
    from statsmodels.stats.multitest import multipletests
    p = np.random.default_rng(0).uniform(size=200) ** 3     # mix of small and large
    expected = multipletests(p, alpha=0.05, method="fdr_bh")[0]
    assert (benjamini_hochberg(p) == expected).all()