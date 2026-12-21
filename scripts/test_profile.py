import unittest
import tempfile
from datetime import date, timedelta
from pathlib import Path
from unittest.mock import patch
from urllib.error import URLError
from xml.etree import ElementTree as ET

from generate_profile import fetch, main, parse_calendar, render_mission, render_stats, streaks


class ProfileChecks(unittest.TestCase):
    def test_streaks(self):
        def run(levels):
            return streaks([(date(2026, 1, i), v) for i, v in enumerate(levels, 1)])
        self.assertEqual(run([0, 0]), (0, 0))
        self.assertEqual(run([1, 4, 0]), (2, 2))
        self.assertEqual(run([1, 4, 0, 0]), (0, 2))
        self.assertEqual(run([2, 1, 0, 3]), (1, 2))
        self.assertEqual(streaks([(date(2026, 1, 1), 1), (date(2026, 1, 3), 1)]), (1, 1))

    def test_monthly_chart_counts_active_days_not_intensity(self):
        svg = render_stats({'public_repos': 13, 'followers': 3}, [(date(2026, 1, 31), 4), (date(2026, 2, 1), 0), (date(2026, 2, 2), 2)], 6)
        root = ET.fromstring(svg)
        titles = [node.text for node in root.iter('{http://www.w3.org/2000/svg}title')]
        self.assertIn('January 2026: 1 active days in the displayed calendar', titles)
        self.assertIn('February 2026: 1 active days in the displayed calendar', titles)

    def test_workflow_token_is_only_sent_to_github_api(self):
        with patch.dict('os.environ', {'GITHUB_TOKEN': 'test-token'}), patch('urllib.request.urlopen') as open_url:
            open_url.return_value.__enter__.return_value.read.return_value = b'ok'
            fetch('https://api.github.com/users/ThouSyntaxTerror')
            self.assertEqual(open_url.call_args.args[0].get_header('Authorization'), 'Bearer test-token')
            fetch('https://github.com/users/ThouSyntaxTerror/contributions')
            self.assertIsNone(open_url.call_args.args[0].get_header('Authorization'))

    def test_refresh_failure_preserves_existing_graphics(self):
        for response in (URLError('GitHub unavailable'), '<html>Unexpected login page</html>'):
            with self.subTest(response=response), tempfile.TemporaryDirectory() as directory:
                assets = Path(directory)
                existing = assets / 'contributions.svg'
                existing.write_bytes(b'<svg>last good calendar</svg>')
                failure = {'side_effect': response} if isinstance(response, Exception) else {'return_value': response}
                with patch('generate_profile.ASSETS', assets), patch('generate_profile.fetch', **failure):
                    with self.assertRaises((URLError, ValueError)):
                        main()
                self.assertEqual(existing.read_bytes(), b'<svg>last good calendar</svg>')
                self.assertEqual([file.name for file in assets.iterdir()], ['contributions.svg'])

    def test_calendar_order_and_real_levels(self):
        source = '<h2>12 contributions in the last year</h2><td data-date="2026-01-02" data-level="4"></td><td data-date="2026-01-01" data-level="0"></td>'
        days, total = parse_calendar(source)
        self.assertEqual(total, 12)
        self.assertEqual(days, [(date(2026, 1, 1), 0), (date(2026, 1, 2), 4)])

    def test_bad_calendar_is_rejected(self):
        for source in ('login page', '<h2>1 contributions in the last year</h2><td data-date="2026-01-01" data-level="8"></td>'):
            with self.subTest(source=source), self.assertRaises(ValueError):
                parse_calendar(source)

    def test_duplicate_and_impossible_dates_are_rejected(self):
        header = '<h2>12 contributions in the last year</h2>'
        cell = '<td data-date="2026-01-01" data-level="1"></td>'
        for calendar in (cell + cell, '<td data-date="2026-02-30" data-level="1"></td>'):
            with self.subTest(calendar=calendar), self.assertRaises(ValueError):
                parse_calendar(header + calendar)

    def test_empty_and_active_calendars_render(self):
        for days in ([(date(2026, 1, 1), 0)], [(date(2026, 1, 1), 4)]):
            for animated in (False, True):
                svg = render_mission(days, 0, animated)
                ET.fromstring(svg)
                self.assertIn('2026-01-01', svg)
                self.assertEqual('animateMotion' in svg, animated and any(level for _, level in days))

    def test_footer_clears_rocket_exhaust(self):
        svg = ET.fromstring(render_mission([(date(2026, 11, 28), 4)], 1))
        footer = next(t for t in svg.iter('{http://www.w3.org/2000/svg}text') if t.text == '1 contributions in the last year')
        bottom_rocket_tip = 181 + 6 * 22 + 36 + 27
        self.assertGreaterEqual(float(footer.get('y')), bottom_rocket_tip + 20)

    def test_sweep_targets_are_real_and_effects_are_synchronised(self):
        source = [(date(2026, 1, day), day % 5) for day in range(1, 30)]
        svg = ET.fromstring(render_mission(source, 40))
        ns = '{http://www.w3.org/2000/svg}'
        targets = [g for g in svg.iter(ns+'g') if g.get('data-hit-date')]
        self.assertEqual(len(targets), 18)
        active = {d.isoformat() for d, level in source if level}
        self.assertTrue({g.get('data-hit-date') for g in targets} <= active)
        for animation in svg.iter():
            if animation.get('keyTimes'):
                times = list(map(float, animation.get('keyTimes').split(';')))
                self.assertEqual(times, sorted(times))
                self.assertEqual((times[0], times[-1]), (0, 1))
        static = render_mission(source, 40, False)
        self.assertNotIn('<animate', static)

    def test_full_year_timing_stays_inside_loop(self):
        days = [(date(2026, 1, 1)+timedelta(days=i), 4) for i in range(365)]
        svg = ET.fromstring(render_mission(days, 365))
        for animation in svg.iter():
            if animation.get('keyTimes'):
                times = list(map(float, animation.get('keyTimes').split(';')))
                self.assertEqual(times, sorted(times))
                self.assertTrue(all(0 <= t <= 1 for t in times))


if __name__ == '__main__':
    unittest.main()
