import pandas as pd
import pytest

from stats_tests import load_data, perform_t_test, perform_anova, perform_chi_square


def test_t_test_finds_a_difference_between_separated_groups():
    group1 = [5.1, 5.5, 4.9, 5.3, 5.0]
    group2 = [6.2, 6.0, 6.4, 6.1, 6.3]
    t_statistic, p_value = perform_t_test(group1, group2)
    assert t_statistic < 0
    assert p_value < 0.001


def test_t_test_finds_no_difference_between_overlapping_groups():
    group1 = [5.0, 5.2, 4.8, 5.1, 4.9]
    group2 = [5.1, 4.9, 5.2, 5.0, 4.8]
    _, p_value = perform_t_test(group1, group2)
    assert p_value > 0.5


def test_anova_finds_a_difference_between_separated_groups():
    groups = [[1.0, 1.1, 0.9], [5.0, 5.2, 4.8], [9.0, 9.1, 8.9]]
    f_statistic, p_value = perform_anova(groups)
    assert f_statistic > 100
    assert p_value < 0.001


def test_anova_finds_no_difference_between_identical_groups():
    groups = [[1.0, 2.0, 3.0], [1.0, 2.0, 3.0]]
    _, p_value = perform_anova(groups)
    assert p_value == pytest.approx(1.0)


def test_chi_square_finds_an_association():
    table = pd.DataFrame([[30, 5], [5, 30]])
    chi2_statistic, p_value = perform_chi_square(table)
    assert chi2_statistic > 10
    assert p_value < 0.001


def test_chi_square_finds_no_association_in_a_balanced_table():
    table = pd.DataFrame([[20, 20], [20, 20]])
    chi2_statistic, p_value = perform_chi_square(table)
    assert chi2_statistic == pytest.approx(0.0, abs=1e-9)
    assert p_value == pytest.approx(1.0)


def test_load_data_reads_a_csv(tmp_path):
    path = tmp_path / "sample.csv"
    path.write_text("group,score\na,1\na,2\nb,3\n")
    data = load_data(path)
    assert list(data.columns) == ["group", "score"]
    assert len(data) == 3
    assert data["score"].sum() == 6
