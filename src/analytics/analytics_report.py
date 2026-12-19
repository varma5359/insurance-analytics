
from src.analytics.hospital_analysis import analyze_hospital_claims
from src.analytics.treatment_analysis import analyze_treatment_claims
from src.analytics.regional_analysis import analyze_regional_claims
from src.analytics.customer_analysis import analyze_customer_claims
from src.analytics.rejection_analysis import analyze_claim_rejections
from src.analytics.settlement_analysis import analyze_settlement_time
from src.analytics.financial_analysis import analyze_premium_collection
from src.analytics.renewal_analysis import analyze_policy_renewals
from src.analytics.trend_analysis import analyze_monthly_claim_trends
from src.analytics.suspicious_claim_analysis import identify_suspicious_claims


def generate_analytics_report(claims_data, policies_data):

    print("\n========================================")
    print("GENERATING INSURANCE BUSINESS REPORTS")
    print("========================================")

    # 1. Hospital analysis
    hospital_report = analyze_hospital_claims(claims_data)

    # 2. Treatment analysis
    treatment_report = analyze_treatment_claims(claims_data)

    # 3. Regional analysis
    regional_report = analyze_regional_claims(claims_data)

    # 4. Customer analysis
    customer_report = analyze_customer_claims(claims_data)

    # 5. Rejection analysis
    rejection_report = analyze_claim_rejections(claims_data)

    # 6. Settlement analysis
    settlement_report = analyze_settlement_time(claims_data)

    # 7. Financial analysis
    financial_report = analyze_premium_collection(policies_data)

    # 8. Renewal analysis
    renewal_report = analyze_policy_renewals(policies_data)

    # 9. Monthly trend analysis
    trend_report = analyze_monthly_claim_trends(claims_data)

    # 10. Suspicious claim analysis
    suspicious_report = identify_suspicious_claims(claims_data)

    # Store all reports
    reports = {
        "hospital_analysis": hospital_report,
        "treatment_analysis": treatment_report,
        "regional_analysis": regional_report,
        "customer_analysis": customer_report,
        "rejection_analysis": rejection_report,
        "settlement_analysis": settlement_report,
        "financial_analysis": financial_report,
        "renewal_analysis": renewal_report,
        "trend_analysis": trend_report,
        "suspicious_claims": suspicious_report
    }

    # Create reports folder
    from pathlib import Path

    output_folder = Path("reports")
    output_folder.mkdir(parents=True, exist_ok=True)

    # Save each report as CSV
    for report_name, report_data in reports.items():

        output_file = output_folder / (report_name + ".csv")

        report_data.to_csv(
            output_file,
            index=False
        )

        print("Report saved:", output_file)

    print("\n========================================")
    print("ALL ANALYTICS REPORTS GENERATED")
    print("========================================")

    return reports
