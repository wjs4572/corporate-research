import os
from typing import List, Optional, Dict, Any
from openai_docx_generator import generate_company_report, list_models, ReportResult  # hypothetical API

PROMPTS_DIR = os.path.join(os.path.dirname(__file__), '..', 'prompts')


def list_templates() -> List[str]:
    """List available prompt templates in the prompts directory."""
    return [f for f in os.listdir(PROMPTS_DIR) if f.endswith('.pgsql') or f.endswith('.txt')]


def list_available_models() -> List[str]:
    """List available AI models from the library."""
    return list_models()


def generate_report(
    companies: Any,  # str or List[str]
    template: str,
    model: Optional[str] = None,
    date: Optional[str] = None,
    out_path: Optional[str] = None
) -> Any:
    """
    Generate a company report for one or more companies. Returns a single result dict or a list of result dicts.
    """
    if isinstance(companies, str):
        companies = [companies]
    results = []
    template_path = os.path.join(PROMPTS_DIR, template)
    if not os.path.exists(template_path):
        raise FileNotFoundError(f"Template not found: {template_path}")
    for company in companies:
        substitutions = {"CORPORATE_NAME": company}
        if date:
            substitutions["TARGET_DATE"] = date
        result: ReportResult = generate_company_report(
            prompt_path=template_path,
            substitutions=substitutions,
            model=model,
            out_path=out_path
        )
        response = {
            "id": result.query_id,
            "logs": result.prompt_log_entry + "\n" + result.report_log_entry,
            "cost": result.total_cost,
            "file_path": result.output_path,
            "file_content": None,
            "parameters": {
                "company": company,
                "template": template,
                "model": model,
                "date": date,
                "out_path": out_path
            }
        }
        if not result.output_path or not os.path.exists(result.output_path):
            response["file_content"] = getattr(result, 'file_content', None)
        results.append(response)
    if len(results) == 1:
        return results[0]
    return results
