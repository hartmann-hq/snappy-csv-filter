from csv_filter.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_f8e2bd():
    raw = [" bravo ", "amber\n", "  ", "ledger"]
    assert process_data(raw) == ["bravo", "amber", "ledger"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == ","
    assert run_diagnostic(verbose=False) == 0
