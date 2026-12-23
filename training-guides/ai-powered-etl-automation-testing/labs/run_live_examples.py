"""Run the live examples and print evidence a learner can compare."""

from __future__ import annotations

from ai_lab import chatbot_route, create_defect, generate_test_cases, generate_test_data, predict_failure_risk
from etl_checks import run_all_checks
from pandas_labs import country_summary, reconcile_customers
from python_labs import classify_credit_limit, default_status, load_customer_ids, normalize_email
from pyspark_labs import duplicate_current_customers, missing_customers, stop_spark


def main() -> None:
    print("MODULE 1")
    print("normalized email:", normalize_email(" Ada.Lovelace@Example.com "))
    print("default status:", default_status(""))
    print("credit band:", classify_credit_limit("1000.50"))
    print("source ids:", load_customer_ids())

    print("\nMODULE 2")
    print(reconcile_customers().to_string(index=False))
    print(country_summary().to_string(index=False))

    print("\nMODULE 4")
    print("spark duplicate current keys:", duplicate_current_customers())
    print("spark missing keys:", missing_customers())

    print("\nMODULE 5")
    case = generate_test_cases("What should happen when status is blank?")
    print("retrieved:", case["retrieved_sections"])
    print("generated check:", case["check"])
    print("chatbot route:", chatbot_route("Please generate test data for lookup failures"))
    print("sample test data:", generate_test_data()[0])

    print("\nMODULE 6 defective target")
    results = run_all_checks(use_clean_target=False)
    for result in results:
        print(f"{result['status']:4} {result['check']}: {result['detail']}")
    defect = create_defect(next(item for item in results if item["status"] == "FAIL"))
    print("defect:", defect["title"], defect["failed_keys"])
    history = [{"check": item["check"], "status": item["status"]} for item in results]
    print("highest risk:", predict_failure_risk(history)[0])

    print("\nMODULE 6 clean target")
    clean = run_all_checks(use_clean_target=True)
    # Fact and CDC files still contain known breaks, so only dimension checks are expected to pass.
    dim_checks = {
        "record_count",
        "null_value",
        "duplicate_record",
        "metadata",
        "direct_move",
        "transformation_rule",
        "lookup_rule",
        "default_value",
        "derived_column",
        "mandatory_field",
        "standardization",
        "email_validation",
        "date_format",
        "data_type",
        "audit_column",
        "business_rule",
        "primary_key",
        "uniqueness",
        "surrogate_key",
        "full_load",
        "incremental_load",
        "truncate_load",
    }
    for result in clean:
        if result["check"] in dim_checks:
            print(f"{result['status']:4} {result['check']}")
    stop_spark()


if __name__ == "__main__":
    main()
