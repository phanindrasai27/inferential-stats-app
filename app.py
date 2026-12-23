import pandas as pd
import streamlit as st

from stats_tests import load_data, perform_t_test, anova_by_group, perform_chi_square


def render(uploaded_file=None):
    """Draw the page.

    `uploaded_file` is passed only by the tests, so the page can be run on a
    known CSV without a browser. When it is None the uploader is shown as usual.
    """
    st.title("Inferential Statistics Comparison")

    if uploaded_file is None:
        uploaded_file = st.file_uploader("Upload a CSV file", type="csv")

    if uploaded_file is not None:
        data = load_data(uploaded_file)

        st.write("Loaded CSV Data:")
        st.write(data)

        selected_test = st.selectbox("Select a statistical test", ["Independent Samples t-test", "One-way ANOVA", "Chi-Square Test"])

        if selected_test == "Independent Samples t-test":
            st.write("Select two columns for comparison:")
            selected_columns = st.multiselect("Select columns for comparison", data.columns)

            if len(selected_columns) == 2:
                group1_data = data[selected_columns[0]]
                group2_data = data[selected_columns[1]]

                t_statistic, p_value = perform_t_test(group1_data, group2_data)

                st.write("T-Test Results:")
                st.write("T-Statistic:", t_statistic)
                st.write("P-Value:", p_value)

                if 0.01 <= p_value <= 0.05:
                    st.write("P-value suggests a moderate level of significance.")
                    st.write("Mean of", selected_columns[0], ":", group1_data.mean())
                    st.write("Mean of", selected_columns[1], ":", group2_data.mean())
                    st.write("Conclusion: There might be a significant difference between the groups.")
                elif p_value < 0.01:
                    st.write("P-value suggests a strong level of significance.")
                    st.write("Mean of", selected_columns[0], ":", group1_data.mean())
                    st.write("Mean of", selected_columns[1], ":", group2_data.mean())
                    st.write("Conclusion: There is a significant difference between the groups.")
                else:
                    st.write("P-value suggests no significant difference between the groups.")

        # Similar sections for ANOVA and Chi-Square tests

        elif selected_test == "One-way ANOVA":
            group_column = st.selectbox("Select a column for grouping", data.columns)
            outcome_options = [column for column in data.columns
                               if column != group_column
                               and pd.api.types.is_numeric_dtype(data[column])]

            if not outcome_options:
                st.warning("Every column other than the grouping column holds text, "
                           "so there is no numeric column to compare across groups.")
            else:
                outcome_column = st.selectbox("Select a numeric column to compare", outcome_options)

                f_statistic, p_value, means = anova_by_group(data, group_column, outcome_column)

                st.write("ANOVA Results:")
                st.write("F-Statistic:", f_statistic)
                st.write("P-Value:", p_value)

                if p_value < 0.05:
                    st.write("P-value suggests a significant difference between groups.")
                    for name, mean in means:
                        st.write("Mean of", outcome_column, "for group", name, ":", mean)
                    st.write("Conclusion: There is a significant difference between at least one pair of groups.")
                else:
                    st.write("P-value suggests no significant difference between groups.")

        elif selected_test == "Chi-Square Test":
            st.write("Select two categorical columns for comparison:")
            selected_columns = st.multiselect("Select columns for comparison", data.columns)

            if len(selected_columns) == 2:
                crosstab_data = pd.crosstab(data[selected_columns[0]], data[selected_columns[1]])

                chi2_statistic, p_value = perform_chi_square(crosstab_data)

                st.write("Chi-Square Test Results:")
                st.write("Chi-Square Statistic:", chi2_statistic)
                st.write("P-Value:", p_value)

                if p_value < 0.05:
                    st.write("P-value suggests a significant association between the variables.")
                    st.write("Conclusion: There is evidence of a relationship between the categorical variables.")
                else:
                    st.write("P-value suggests no significant association between the variables.")


if __name__ == "__main__":
    render()
