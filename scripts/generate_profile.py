"""Refresh public profile graphics with Python's standard library only."""
import json
import math
import os
import re
import urllib.request
from datetime import date, timedelta
from html import escape
from html.parser import HTMLParser
from pathlib import Path

USER = 'ThouSyntaxTerror'
ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / 'assets'
ACCENT, HIGHLIGHT, TEXT, MUTED = '#8bbfb5', '#bfe4d8', '#e7edf2', '#a5adb7'


class CalendarParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.days = {}

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if 'data-date' in attrs and 'data-level' in attrs:
            day, level = date.fromisoformat(attrs['data-date']), int(attrs['data-level'])
            if level not in range(5):
                raise ValueError('Unexpected contribution level')
            if day in self.days:
                raise ValueError('Duplicate contribution date')
            self.days[day] = level


def parse_calendar(source):
    parser = CalendarParser()
    parser.feed(source)
    total = re.search(r'([\d,]+)\s+contributions?\s+in the last year', source)
    if not parser.days or total is None:
        raise ValueError('GitHub calendar markup changed or could not be read')
    return sorted(parser.days.items()), int(total.group(1).replace(',', ''))


def text(x, y, value, size=16, color=TEXT, weight=400, extra=''):
    return f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{weight}" {extra}>{escape(str(value))}</text>'


def panel(body, height, label):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="{height}" viewBox="0 0 1000 {height}" role="img" aria-labelledby="title">
<title id="title">{escape(label)}</title>
<style>text{{font-family:Segoe UI,Arial,sans-serif}}.mono{{font-family:Consolas,monospace}}</style>
<rect x=".5" y=".5" width="999" height="{height-1}" rx="10" fill="#14191f" stroke="#303840"/>
<path d="M32 1H116" stroke="#8bbfb5" stroke-width="2"/>
{body}</svg>'''


def render_hero():
    b = text(40, 48, '@ThouSyntaxTerror / SOFTWARE & SYSTEMS', 11, ACCENT, 600, 'letter-spacing="1.5"')
    b += text(37, 122, 'Atharv More', 60, TEXT, 600, 'letter-spacing="-2"')
    b += text(40, 165, 'Thoughtful code. Useful things.', 22, TEXT)
    b += text(40, 207, 'Software development · Local AI · Geospatial data', 16, MUTED)
    b += '<path d="M744 55H928V215H744Z M724 75H948V195H724Z" fill="none" stroke="#8bbfb5" stroke-opacity=".2"/>'
    b += '<path d="M771 162L800 99L829 162M782 140H818M841 162V99L869 136L897 99V162" fill="none" stroke="#bfe4d8" stroke-width="3" stroke-linejoin="round"/>'
    b += text(836, 190, 'BUILD / LEARN / REFINE', 8, MUTED, 400, 'text-anchor="middle" letter-spacing="1.4"')
    return panel(b, 250, 'Atharv More — software development, local AI and geospatial data.')


def render_mission(days, total, animated=True):
    start = days[0][0] - timedelta(days=(days[0][0].weekday()+1)%7)
    colors = ['#20272e', '#29423f', '#426861', '#65978c', ACCENT]
    cells = []
    for day, level in days:
        offset = (day-start).days
        cells.append((day, level, 63+offset//7*17, 181+offset%7*22))
    active = [cell for cell in cells if cell[1]]
    # shortcut: sample 18 actual active days across the year; raise for a longer sweep.
    count = min(18, len(active))
    targets = [active[round(i*(len(active)-1)/(count-1))] for i in range(count)] if count > 1 else active
    arrival = {}
    flight = ''
    if targets:
        points = [(targets[0][2]-35, targets[0][3]+36)] + [(x, y+36) for _,_,x,y in targets] + [(targets[-1][2]+35, targets[-1][3]+36)]
        lengths = [math.dist(a,b) for a,b in zip(points,points[1:])]
        distance = sum(lengths)
        arrival = {cell[0]: sum(lengths[:i+1])/distance for i,cell in enumerate(targets)}
        flight = 'M'+' L'.join(f'{x} {y}' for x,y in points)

    b = text(36, 63, 'ACTIVITY / LAST 12 MONTHS', 11, ACCENT, 600, 'letter-spacing="2"')
    b += text(36, 104, 'A year of making things', 28, TEXT, 700)
    b += text(37, 132, 'A small flight through my contribution history.', 12, MUTED)
    b += text(765, 66, 'UPDATED DAILY', 11, MUTED)
    b += text(765, 92, f'{len(active):03d} ACTIVE DAYS', 15, ACCENT, 600)
    b += text(765, 115, f'{count:02d} FLIGHT WAYPOINTS', 11, MUTED)
    b += '<path d="M36 169V155H52M948 155H964V169M36 377V393H52M948 393H964V377" fill="none" stroke="#426861"/>'
    for row, label in enumerate('SMTWTFS'):
        b += text(39, 185+row*22, label, 8, '#929ca6')
    for day,level,x,y in cells:
        if day.day == 1:
            b += text(x-6, 163, day.strftime('%b').upper(), 9, MUTED)
        b += f'<rect x="{x-6}" y="{y-6}" width="12" height="12" fill="#20272e"><title>{day.isoformat()}: contribution intensity {level}/4</title></rect>'
        if not level:
            continue
        at = arrival.get(day)
        hit = animated and at is not None
        b += f'<g'+(f' data-hit-date="{day.isoformat()}"' if hit else '')+'>'
        if hit:
            b += f'<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;{at:.6f};{min(.999999,at+.001):.6f};1" dur="22s" repeatCount="indefinite"/>'
        b += f'<path d="M{x-3} {y-6}l7 1 3 6-5 5-7-3-2-5Z" fill="{colors[level]}" stroke="#bfe4d8" stroke-opacity=".4"/></g>'

    if animated and targets:
        b += f'<path d="{flight}" fill="none" stroke="#334d48" stroke-width="1" stroke-dasharray="2 7"/>'
        ship = f'<path d="M0-13L4-5L4 4L12 15L3 12V17H-3V12L-12 15L-4 4V-5Z" fill="{TEXT}"/><path d="M-3 15L0 27L3 15" fill="{ACCENT}"><animate attributeName="opacity" values="1;.35;1" dur=".3s" repeatCount="indefinite"/></path><path d="M0-4L2 3H-2Z" fill="{ACCENT}"/>'
        b += f'<g><animateMotion path="{flight}" dur="22s" repeatCount="indefinite" calcMode="linear"/>{ship}</g>'
        for i,(day,level,x,y) in enumerate(targets):
            at = arrival[day]
            pre, after = at-.004, min(.999999, at+.028)
            times = f'0;{pre:.6f};{at:.6f};{after:.6f};1'
            b += f'<path d="M{x} {y+23}V{y+2}" stroke="{HIGHLIGHT}" stroke-width="2" opacity="0"><animate attributeName="opacity" values="0;0;1;0;0" keyTimes="{times}" dur="22s" repeatCount="indefinite"/></path>'
            b += f'<g opacity="0"><animate attributeName="opacity" values="0;0;1;0;0" keyTimes="{times}" dur="22s" repeatCount="indefinite"/>'
            b += f'<path d="M{x-13} {y}h6M{x+7} {y}h6M{x} {y-13}v6M{x} {y+7}v6" stroke="{HIGHLIGHT}"/>'
            for dx,dy in [(-16,-15),(17,-12),(-14,16),(15,18)]:
                b += f'<g><animateTransform attributeName="transform" type="translate" values="0 0;0 0;{dx} {dy};{dx} {dy}" keyTimes="0;{at:.6f};{after:.6f};1" dur="22s" repeatCount="indefinite"/><path d="M{x-2} {y-2}l4 1-1 4-3-1Z" fill="{HIGHLIGHT}"/></g>'
            b += '</g>'
            b += f'<text x="57" y="418" fill="{ACCENT}" font-size="11" opacity="0">HIT {i+1:02d}/{count:02d} / {day.isoformat()}<animate attributeName="opacity" values="0;0;1;0;0" keyTimes="{times}" dur="22s" repeatCount="indefinite"/></text>'
    b += text(36, 450, f'{total:,} contributions in the last year', 14, TEXT, 600)
    b += text(36, 478, f'{days[0][0]:%d %b %Y} — {days[-1][0]:%d %b %Y} / contribution intensity', 10, MUTED)
    b += text(730, 450, 'LESS', 10, MUTED)
    for i,c in enumerate(colors):
        b += f'<rect x="{770+i*22}" y="439" width="14" height="14" fill="{c}"/>'
    b += text(889, 450, 'MORE', 10, MUTED)
    return panel(b, 500, f'{total} contributions in the last year. '+('Animated asteroid sweep with rocket shots and fragments. ' if animated else 'Static activity archive. ')+'Every cell is a real contribution day; brightness indicates activity intensity. The flight samples up to 18 active days.')


def streaks(days):
    # The final calendar day may still be in progress.
    current = longest = 0
    previous = None
    for day, level in days:
        if previous is not None and (day - previous).days != 1:
            current = 0
        if level:
            current += 1
            longest = max(longest, current)
        elif day != days[-1][0]:
            current = 0
        previous = day
    return current, longest


def render_stats(profile, days, total):
    body = text(36, 42, 'A little momentum', 18, TEXT, 600)
    for x,value,label in [(38,profile['public_repos'],'PUBLIC REPOS'),(280,profile['followers'],'FOLLOWERS'),(522,total,'CONTRIBUTIONS'),(764,sum(bool(level) for _,level in days),'ACTIVE DAYS')]:
        body += text(x, 100, f'{value:,}', 40, TEXT, 600)+text(x, 126, label, 10, MUTED, 500, 'letter-spacing="1.2"')
    body += '<path d="M38 150H962" stroke="#303840"/>'
    body += text(38, 182, 'THE RHYTHM', 10, ACCENT, 600, 'letter-spacing="1.5"')
    body += text(38, 205, 'Active days by month', 12, MUTED)
    months = {}
    for day, level in days:
        key = day.replace(day=1)
        months[key] = months.get(key, 0) + bool(level)
    for i,(month,count) in enumerate(months.items()):
        x = 280+i*52
        height = count/31*55
        body += f'<rect x="{x}" y="{220-height:.2f}" width="30" height="{height:.2f}" rx="2" fill="{ACCENT}"><title>{month:%B %Y}: {count} active days in the displayed calendar</title></rect>'
        body += text(x+15, 239, month.strftime('%b'), 9, MUTED, extra='text-anchor="middle"')
    current, longest = streaks(days)
    body += '<path d="M38 261H962" stroke="#303840"/>'
    for x, count, label in [(38, current, 'CURRENT STREAK'), (280, longest, 'BEST IN PERIOD')]:
        body += text(x, 294, label, 11, ACCENT, 600, 'letter-spacing="1.2"')
        body += text(x, 335, f'{count} day' + ('' if count == 1 else 's'), 31, TEXT, 600)
    body += text(522, 294, 'LAST 28 DAYS', 11, ACCENT, 600, 'letter-spacing="1.2"')
    for i, (day, level) in enumerate(days[-28:]):
        color = HIGHLIGHT if level else '#303840'
        body += f'<rect x="{522+i*16}" y="313" width="11" height="21" rx="3" fill="{color}"><title>{day} {"active" if level else "inactive"}</title></rect>'
    body += text(38, 374, f'PUBLIC GITHUB DATA / {days[0][0]:%d %b %Y} — {days[-1][0]:%d %b %Y} / EDGE MONTHS MAY BE PARTIAL', 10, MUTED)
    return panel(body, 398, f'Public GitHub activity. Current streak {current} days. Longest in the displayed period {longest} days.')


def fetch(url):
    request = urllib.request.Request(url, headers={'User-Agent': USER+'-profile-generator', 'Accept': 'application/vnd.github+json' if 'api.github.com' in url else 'text/html'})
    if url.startswith('https://api.github.com/') and os.environ.get('GITHUB_TOKEN'):
        request.add_header('Authorization', 'Bearer ' + os.environ['GITHUB_TOKEN'])
    with urllib.request.urlopen(request, timeout=40) as response:
        return response.read().decode('utf-8')


def main():
    days,total = parse_calendar(fetch(f'https://github.com/users/{USER}/contributions'))
    if len(days) < 350 or (days[-1][0]-days[0][0]).days > 371:
        raise ValueError('Incomplete contribution calendar; keeping existing graphics')
    profile = json.loads(fetch(f'https://api.github.com/users/{USER}'))
    if profile.get('login','').lower() != USER.lower():
        raise ValueError('Unexpected profile response')
    files = {'hero.svg':render_hero(), 'telemetry.svg':render_stats(profile,days,total), 'contributions.svg':render_mission(days,total), 'contributions-static.svg':render_mission(days,total,False)}
    from xml.etree import ElementTree as ET
    for svg in files.values():
        ET.fromstring(svg)
    ASSETS.mkdir(exist_ok=True)
    for name,svg in files.items():
        destination = ASSETS/name
        temporary = destination.with_suffix('.tmp')
        temporary.write_text(svg,encoding='utf-8')
        temporary.replace(destination)
    print(f'Generated {len(files)} SVGs from {len(days)} days; {total} real contributions.')


if __name__ == '__main__':
    main()
