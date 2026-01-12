import argparse
from report_service import report_service, cost_tracking, logging_utils

def main():
    parser = argparse.ArgumentParser(description="Generate company report(s) using the report_service API.")
    parser.add_argument('--company', type=str, nargs='+', required=True, help='Company name(s), space separated for batch')
    parser.add_argument('--template', type=str, required=True, help='Template filename (in prompts/)')
    parser.add_argument('--model', type=str, default=None, help='AI model to use (optional)')
    parser.add_argument('--date', type=str, default=None, help='Date for the report (optional)')
    parser.add_argument('--out_path', type=str, default=None, help='Output directory (optional)')
    args = parser.parse_args()

    # Accept one or more companies
    companies = args.company if len(args.company) > 1 else args.company[0]
    results = report_service.generate_report(
        companies=companies,
        template=args.template,
        model=args.model,
        date=args.date,
        out_path=args.out_path
    )
    # Always print as a list for consistency
    if not isinstance(results, list):
        results = [results]
    for result in results:
        print("Result:", result)
        if result["id"] and result["cost"]:
            cost_tracking.log_cost(result["id"], result["cost"])
        if result["id"] and result["logs"]:
            logging_utils.log_app(result["id"], result["logs"])

if __name__ == "__main__":
    main()
