import unittest

from chsdi.models.bod import get_latest_year_from_timestamps


class TestLatestYearFromTimestamps(unittest.TestCase):

    def test_years(self):
        self.assertEqual(get_latest_year_from_timestamps(['2016', '2018', '2017']), 2018)

    def test_dates(self):
        self.assertEqual(get_latest_year_from_timestamps(['20240101', '20250101']), 2025)

    def test_all_placeholders_are_ignored(self):
        for placeholder in ('9999', '99990101', '99991231'):
            self.assertEqual(
                get_latest_year_from_timestamps([placeholder, '20250101', '20240101']), 2025)

    def test_iso_dates(self):
        self.assertEqual(get_latest_year_from_timestamps(['2020-01-01', '2021-06-30']), 2021)

    def test_no_real_year(self):
        self.assertIsNone(get_latest_year_from_timestamps(['current']))
        self.assertIsNone(get_latest_year_from_timestamps(['99990101']))
        self.assertIsNone(get_latest_year_from_timestamps([]))
        self.assertIsNone(get_latest_year_from_timestamps(None))
