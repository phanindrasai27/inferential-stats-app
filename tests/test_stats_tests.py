import io
from pathlib import Path

import pandas as pd
import pytest
from streamlit.testing.v1 import AppTest

from app import render
from stats_tests import load_data, perform_t_test, anova_by_group, perform_anova, perform_chi_square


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


def test_anova_by_group_reports_the_mean_of_each_group():
    data = pd.DataFrame({"group": ["A", "A", "A", "B", "B", "B"],
                         "score": [10, 11, 12, 100, 101, 102]})
    f_statistic, p_value, means = anova_by_group(data, "group", "score")
    assert dict(means) == {"A": 11.0, "B": 101.0}
    assert f_statistic > 0
    assert p_value < 0.01


def test_anova_by_group_ignores_the_other_columns():
    data = pd.DataFrame({"group": ["A", "A", "B", "B"],
                         "score": [1, 2, 3, 4],
                         "other": [50, 60, 70, 80]})
    _, _, means = anova_by_group(data, "group", "score")
    assert dict(means) == {"A": 1.5, "B": 3.5}


def test_anova_by_group_keeps_group_labels_as_text():
    data = pd.DataFrame({"group": [1, 1, 2, 2], "score": [1.0, 3.0, 10.0, 12.0]})
    _, _, means = anova_by_group(data, "group", "score")
    assert dict(means) == {"1": 2.0, "2": 11.0}


def test_page_renders_without_an_upload():
    app = AppTest.from_file(str(Path(__file__).resolve().parents[1] / "app.py")).run()
    assert not app.exception
    assert any("Inferential Statistics Comparison" in title.value for title in app.title)


def test_anova_tab_offers_only_numeric_outcomes_and_reports_group_means():
    csv_text = "group,score,label\nA,10,first\nA,11,second\nB,100,third\nB,101,fourth\n"
    script = ("import io\n"
              "from app import render\n"
              "render(uploaded_file=io.StringIO(" + repr(csv_text) + "))\n")
    at = AppTest.from_string(script).run()
    assert not at.exception

    at.selectbox[0].set_value("One-way ANOVA").run()
    assert not at.exception
    outcome_options = at.selectbox[2].options
    assert "score" in outcome_options
    assert "label" not in outcome_options

    at.selectbox[2].set_value("score").run()
    assert not at.exception
    lines = [markdown.value for markdown in at.markdown]
    group_a = [line for line in lines if "for group A" in line]
    group_b = [line for line in lines if "for group B" in line]
    assert group_a and "10.5" in group_a[0]
    assert group_b and "100.5" in group_b[0]


def test_anova_tab_says_so_when_no_numeric_column_is_left():
    csv_text = "group,label\nA,first\nB,second\n"
    script = ("import io\n"
              "from app import render\n"
              "render(uploaded_file=io.StringIO(" + repr(csv_text) + "))\n")
    at = AppTest.from_string(script).run()
    assert not at.exception

    at.selectbox[0].set_value("One-way ANOVA").run()
    assert not at.exception
    assert len(at.selectbox) == 2
    assert any("no numeric column" in warning.value for warning in at.warning)
