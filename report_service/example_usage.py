# example_usage.py
# Example of how to call the report_service API from another Python process (e.g., a servlet)
from report_service import report_service, cost_tracking, logging_utils

def main():
    # List available templates
    print("Templates:", report_service.list_templates())
    # List available models
    print("Models:", report_service.list_available_models())
    # Generate a report
    result = report_service.generate_report(
        company="Apple Inc.",
        template="corporateReport-Template.pgsql",
        model="gpt-3.5-turbo",
        date="September 5, 2025",
        out_path="../out"
    )
    print("Result:", result)
    # Log cost and application logs
    if result["id"] and result["cost"]:
        cost_tracking.log_cost(result["id"], result["cost"])
    if result["id"] and result["logs"]:
        logging_utils.log_app(result["id"], result["logs"])

if __name__ == "__main__":
    main()
