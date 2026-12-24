#  Copyright (c) 2025-2026 National Institute for Space Research (INPE) (https://www.gov.br/inpe/pt-br). Documentation, source code, and more details about the AdaptaBrasil project are available at: https://github.com/AdaptaBrasil/.
"""Unit tests for ProportionalityProcessing.validate_zero_sum_rows (zero sum rows are warnings)."""

from decimal import Decimal

import pandas as pd

from data_validate.helpers.common.validation.proportionality_processing import ProportionalityProcessing


def _run(values_value):
    row_sums = pd.Series([Decimal("0"), Decimal("1")])
    ids = pd.Series(["3553658", "3500105"])
    df_data = pd.DataFrame({"20-2022": ["0", "1"]})
    sp_df_values = pd.DataFrame({"id": ["3553658", "3500105"], "20-2022": [values_value, "0.5"]})
    return ProportionalityProcessing.validate_zero_sum_rows(
        row_sums, ids, df_data, sp_df_values, "id", "DI", "proporcionalidades.xlsx", "valores.xlsx"
    )


class TestValidateZeroSumRows:
    def test_nonzero_value_gives_one_message(self):
        messages = _run("0,7")
        assert len(messages) == 1
        assert "'3553658'" in messages[0]
        assert "'20-2022'" in messages[0]

    def test_zero_value_gives_no_message(self):
        assert _run("0") == []

    def test_di_value_gives_no_message(self):
        assert _run("DI") == []

    def test_no_zero_sum_gives_no_message(self):
        row_sums = pd.Series([Decimal("1")])
        messages = ProportionalityProcessing.validate_zero_sum_rows(
            row_sums, pd.Series(["1"]), pd.DataFrame({"p": ["1"]}), pd.DataFrame({"id": ["1"], "p": ["5"]}), "id", "DI", "a", "b"
        )
        assert messages == []
