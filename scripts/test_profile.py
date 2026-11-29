import unittest
from datetime import date
from xml.etree import ElementTree as ET

from generate_profile import parse_calendar, render_mission


class ProfileChecks(unittest.TestCase):
    def test_calendar_order_and_real_levels(self):
        source = '<h2>12 contributions in the last year</h2><td data-date="2026-01-02" data-level="4"></td><td data-date="2026-01-01" data-level="0"></td>'
        days, total = parse_calendar(source)
        self.assertEqual(total, 12)
        self.assertEqual(days, [(date(2026, 1, 1), 0), (date(2026, 1, 2), 4)])

    def test_bad_calendar_is_rejected(self):
        for source in ('login page', '<h2>1 contributions in the last year</h2><td data-date="2026-01-01" data-level="8"></td>'):
            with self.subTest(source=source), self.assertRaises(ValueError):
                parse_calendar(source)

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
        bottom_rocket_tip = 151 + 6 * 23 + 6 + 36 + 26
        self.assertGreaterEqual(float(footer.get('y')), bottom_rocket_tip + 20)


if __name__ == '__main__':
    unittest.main()
