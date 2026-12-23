"""Twenty-two runnable checks that match Module 10 of the training guide."""

from ai_lab import chatbot_route, create_defect, generate_test_cases, retrieve
from etl_checks import read_csv, run_all_checks
from pandas_labs import reconcile_customers
from python_labs import AuditedCustomerRule, classify_credit_limit, default_status, normalize_email
from pyspark_labs import duplicate_current_customers, missing_customers, stop_spark


def _by_name(results, name):
    return next(item for item in results if item["check"] == name)


def test_01_email_is_trimmed_and_lowercased():
    assert normalize_email(" Ada.Lovelace@Example.com ") == "ada.lovelace@example.com"


def test_02_blank_status_defaults_to_active():
    assert default_status("") == "ACTIVE"


def test_03_credit_limit_band():
    assert classify_credit_limit("1000.50") == "HIGH"


def test_04_inheritance_keeps_source_system():
    rule = AuditedCustomerRule("C002", "")
    assert rule.is_active() is True
    assert rule.source_system == "CRM"


def test_05_pandas_finds_missing_and_extra_keys():
    breaks = reconcile_customers()
    assert set(breaks.loc[breaks["break_type"] == "missing_in_target", "customer_id"]) == {"C004"}
    assert set(breaks.loc[breaks["break_type"] == "unexpected_in_target", "customer_id"]) == {"C007"}


def test_06_equal_counts_can_hide_wrong_keys():
    source = read_csv("source_customer.csv")
    target = read_csv("target_dim_customer.csv")
    current = target[target["is_current"] == "Y"]
    assert source["customer_id"].nunique() == current["customer_id"].nunique()
    assert _by_name(run_all_checks(), "record_count")["status"] == "FAIL"


def test_07_duplicate_current_customer():
    assert _by_name(run_all_checks(), "duplicate_record")["failed_keys"] == ["C001"]


def test_08_default_status_break():
    assert _by_name(run_all_checks(), "default_value")["failed_keys"] == ["C002"]


def test_09_lookup_break():
    assert _by_name(run_all_checks(), "lookup_rule")["failed_keys"] == ["C005"]


def test_10_email_transformation_break():
    assert _by_name(run_all_checks(), "transformation_rule")["failed_keys"] == ["C003"]


def test_11_clean_dimension_passes_core_checks():
    results = {item["check"]: item["status"] for item in run_all_checks(use_clean_target=True)}
    for check in ["record_count", "duplicate_record", "lookup_rule", "default_value", "transformation_rule"]:
        assert results[check] == "PASS"


def test_12_fact_balance_break():
    failed = _by_name(run_all_checks(), "fact_table")["failed_keys"]
    assert "A104" in failed
    assert "A105" in failed


def test_13_orphan_fact_row():
    assert _by_name(run_all_checks(), "referential_integrity")["failed_keys"] == ["A105"]


def test_14_spark_duplicate_and_missing_keys():
    try:
        assert duplicate_current_customers() == ["C001"]
        assert missing_customers() == ["C004"]
    finally:
        stop_spark()


def test_15_rag_retrieves_default_rule():
    titles = [chunk["title"] for chunk in retrieve("blank status default")]
    assert "Default" in titles


def test_16_test_case_agent_returns_structured_case():
    case = generate_test_cases("What should happen when status is blank?")
    assert case["check"] == "default_value"
    assert case["expected"]


def test_17_chatbot_routes_test_data_request():
    assert chatbot_route("Please generate test data for lookup failures") == "test_data_agent"


def test_18_defect_agent_writes_evidence():
    defect = create_defect(_by_name(run_all_checks(), "record_count"))
    assert defect is not None
    assert "C004" in str(defect["failed_keys"])


def test_19_passing_check_creates_no_defect():
    assert create_defect(_by_name(run_all_checks(use_clean_target=True), "record_count")) is None


def test_20_incremental_new_key_is_present():
    assert _by_name(run_all_checks(), "incremental_load")["status"] == "PASS"


def test_21_truncate_load_rejects_stale_key():
    assert "C007" in str(_by_name(run_all_checks(), "truncate_load")["failed_keys"])


def test_22_scd2_history_sample_is_valid():
    assert _by_name(run_all_checks(), "dim_type2")["status"] == "PASS"
