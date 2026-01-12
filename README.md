# Corporate Research Report Generator

This tool generates detailed company research reports using OpenAI's GPT model, with support for both single and batch report generation.

## Quick Start

1. Clone the repository and run setup:

   ```bash
   python setup.py
   ```

2. Edit `.env` file and add your OpenAI API key

3. Activate the virtual environment:
   - PowerShell: `.venv\Scripts\Activate.ps1`
   - CMD: `.venv\Scripts\activate.bat`
   - Unix/Mac: `source .venv/bin/activate`

4. Generate a report:

   ```bash
   python cli.py --company "Apple Inc." --template corporateReport-Templatev3.pgsql
   ```

## Features

- Generate formatted DOCX reports with Markdown-style formatting
- Support for batch processing multiple companies
- Customizable prompts with variable substitution
- Smart logging with daily log files
- Configurable OpenAI model selection
- Duplicate report detection and skipping

## Usage

### Single Company Report

```bash
python cli.py --company "Apple Inc." --template corporateReport-Templatev3.pgsql
```

### Multiple Companies (Batch)

```bash
python cli.py --company "Apple Inc." "Microsoft" "Google" --template corporateReport-Templatev3.pgsql
```

### Optional Parameters

```bash
python cli.py --company "Apple Inc." \
  --template corporateReport-Templatev3.pgsql \
  --model gpt-4 \
  --date "January 12, 2026" \
  --out_path ./custom_output
```

**Arguments:**

- `--company`: Company name(s) - space separated for batch processing
- `--template`: Template filename from the `prompts/` directory
- `--model`: OpenAI model to use (optional, default: gpt-3.5-turbo)
- `--date`: Report date in natural language format (optional, defaults to today)
- `--out_path`: Custom output directory (optional, defaults to `./out`)

**Note:** If no date is provided, the system automatically uses today's date. For private companies or when financial data is unavailable, the report will clearly state "Not disclosed" or "Data not publicly available as of [date]."

## Output

## Output

Reports are generated in the `out/` directory with the naming format: `company_report_COMPANY_NAME.docx`

Logs are written to the `logs/` directory with detailed execution information.

## Handling Missing Financial Data

For private companies or when financial data is unavailable:

- The report will clearly state "Financial data not publicly disclosed as of [date]"
- Any available context will be included (funding rounds, estimates from credible sources, etc.)
- All information is properly cited with APA-formatted references
- The system never fabricates numbers or data

**Suggested alternatives when data is missing:**

- Request the report with `--model gpt-4` for more thorough research
- Check if the company has filed any public documents (even if private, some jurisdictions require filings)
- Look for industry reports or analyst coverage that may have estimates
- Consider proxy metrics (e.g., employee count growth, funding rounds, market share data)

## Project Structure

- `cli.py` - Main CLI for report generation
- `setup.py` - Automated setup script
- `report_service/` - Core report generation service
- `openai-docx-generator/` - Document generation library (subrepo)
- `prompts/` - Report templates (subrepo)
- `out/` - Generated DOCX reports
- `logs/` - Execution logs and cost tracking
- `out/` - Generated DOCX reports
- `logs/` - Daily log files

## Updating Subrepos with multigit

This project uses private subrepos for dependencies and templates. To update all subrepos, use the `multigit` tool:

```bash
multigit --clone   # To clone all subrepos initially
multigit           # To update all subrepos to the latest commit
```

**Note:** Both subrepos are private. You must have the necessary access permissions (SSH keys or credentials) configured for your Git hosting service to successfully clone and update them.

Run these commands from the project root directory. This ensures all dependencies and templates are up to date.
