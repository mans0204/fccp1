import unittest
import demographic_data_analyzer

class DemographicDataAnalyzerTestCase(unittest.TestCase):

    def setUp(self):
        self.data = demographic_data_analyzer.calculate_demographic_data(print_data=False)

    def test_race_count(self):
        self.assertTrue('White' in self.data['race_count'])

    def test_average_age_men(self):
        self.assertIsInstance(self.data['average_age_men'], float)

    def test_percentage_bachelors(self):
        self.assertGreater(self.data['percentage_bachelors'], 0)

    def test_higher_education_rich(self):
        self.assertGreaterEqual(self.data['higher_education_rich'], self.data['lower_education_rich'])

    def test_min_work_hours(self):
        self.assertEqual(self.data['min_work_hours'], 1)

    def test_highest_earning_country(self):
        self.assertIsInstance(self.data['highest_earning_country'], str)

    def test_top_IN_occupation(self):
        self.assertIsInstance(self.data['top_IN_occupation'], str)

if __name__ == "__main__":
    unittest.main()

