import unittest
from report_service import report_service

class TestReportService(unittest.TestCase):
    def test_single_company(self):
        # Use a known template and dummy company for test
        template = 'corporateReport-Template.pgsql'
        company = 'apple'
        result = report_service.generate_report(
            companies=company,
            template=template,
            model=None,
            date='September 5, 2025',
            out_path=None
        )
        self.assertIsInstance(result, dict)
        self.assertIn('id', result)
        self.assertIn('logs', result)
        self.assertIn('parameters', result)
        self.assertEqual(result['parameters']['company'], company)

    def test_batch_companies(self):
        template = 'corporateReport-Template.pgsql'
        companies = ['apple', 'microsoft']
        results = report_service.generate_report(
            companies=companies,
            template=template,
            model=None,
            date='September 5, 2025',
            out_path=None
        )
        self.assertIsInstance(results, list)
        self.assertEqual(len(results), 2)
        for idx, result in enumerate(results):
            self.assertIn('id', result)
            self.assertIn('logs', result)
            self.assertIn('parameters', result)
            self.assertEqual(result['parameters']['company'], companies[idx])

if __name__ == '__main__':
    unittest.main()
