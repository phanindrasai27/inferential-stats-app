"""The statistical tests behind the app.

Kept separate from the Streamlit interface so they can be tested on plain
arrays without a running app.
"""

import pandas as pd
from scipy.stats import ttest_ind, f_oneway, chi2_contingency


def load_data(file_path):
    """Read a CSV file into a DataFrame."""
    return pd.read_csv(file_path)


def perform_t_test(group1_data, group2_data):
    """Independent samples t-test. Returns the t statistic and p value."""
    t_statistic, p_value = ttest_ind(group1_data, group2_data)
    return t_statistic, p_value


def perform_anova(groups_data):
    """One-way ANOVA over two or more groups. Returns the F statistic and p value."""
    f_statistic, p_value = f_oneway(*groups_data)
    return f_statistic, p_value


def perform_chi_square(data):
    """Chi-square test of independence on a contingency table.

    Returns the chi-square statistic and p value.
    """
    chi2_statistic, p_value, dof, expected = chi2_contingency(data)
    return chi2_statistic, p_value
