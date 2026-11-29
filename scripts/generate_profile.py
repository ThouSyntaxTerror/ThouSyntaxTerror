"""Refresh public profile graphics with Python's standard library only."""
import json
import math
import re
import urllib.request
from datetime import date, timedelta
from html import escape
from html.parser import HTMLParser
from pathlib import Path

USER = 'ThouSyntaxTerror'
ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / 'assets'
RED, SHOT, TEXT, MUTED = '#ef4444', '#ff8585', '#ececec', '#a3a3a3'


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
<style>text{{font-family:Consolas,DejaVu Sans Mono,monospace}}</style>
<rect x=".5" y=".5" width="999" height="{height-1}" fill="#090909" stroke="#303030"/>
<path d="M.5 30.5H999" stroke="#303030"/>
<rect x="14" y="11" width="8" height="8" fill="#ef4444"/><rect x="28" y="11" width="8" height="8" fill="#5b2525"/><rect x="42" y="11" width="8" height="8" fill="#303030"/>
{body}</svg>'''


def render_hero():
    b = text(24, 68, 'atharv@thousyntaxterror:~', 14, RED)
    b += text(24, 97, '$ whoami', 16, MUTED)
    b += text(24, 153, 'ATHARV MORE', 44, TEXT, 700)
    b += text(26, 189, '@ThouSyntaxTerror', 16, MUTED)
    b += '<path d="M26 219H596" stroke="#303030"/>'
    b += text(26, 252, '$ _', 17, RED, 600)
    b += '<path d="M802 61L895 253H860L837 203H767L744 253H710Z M802 121L779 176H825Z" fill="#ef4444" fill-rule="evenodd"/>'
    b += '<path d="M698 268H908M698 50H730M876 50H908" stroke="#5b2525"/>'
    return panel(b, 292, 'Atharv More, ThouSyntaxTerror. Red and black terminal header.')


def render_mission(days, total, animated=True):
    start = days[0][0] - timedelta(days=(days[0][0].weekday()+1)%7)
    colors = ['#191919', '#542020', '#8e2929', '#c33a3a', RED]
    b = text(36, 66, '$ mission --contributions', 16, RED, 600)
    b += text(36, 98, 'CONTRIBUTION PATROL', 23, TEXT, 600)
    b += text(36, 123, 'source: github / mode: asteroid patrol', 12, MUTED)
    active = []
    for day,level in days:
        offset = (day-start).days
        x,y = 57+offset//7*17, 151+offset%7*23
        b += f'<rect x="{x}" y="{y}" width="12" height="12" rx="0" fill="{colors[level]}"><title>{day.isoformat()}: contribution intensity {level}/4</title></rect>'
        if level:
            active.append((x+6,y+6))
            b += f'<path d="M{x+3} {y+1}l7 1 3 6-5 5-7-3-2-5Z" fill="{colors[level]}" stroke="#ff8585" stroke-opacity=".3"/>'
    # shortcut: cap the flight at 18 targets to keep the SVG small; raise for a longer animation.
    targets = active[-18:]
    if animated and targets:
        path = 'M25 315 ' + ' '.join(f'L{x} {y+36}' for x,y in targets) + ' L970 315'
        b += f'<g><animateMotion dur="24s" repeatCount="indefinite" path="{path}" calcMode="linear"/><path d="M-6 15L0 26L6 15" fill="{SHOT}"><animate attributeName="opacity" values="1;.35;1" dur=".25s" repeatCount="indefinite"/></path><path d="M0-13L7 0V15H-7V0Z" fill="#ececec"/><path d="M-5 3L-12 16L-5 12M5 3L12 16L5 12" fill="{RED}"/><circle cy="0" r="3" fill="#271010"/></g>'
        for i,(x,y) in enumerate(targets):
            # Distance along the same piecewise-linear flight gives the actual arrival time.
            pts=[(25,315)]+[(a,b+36) for a,b in targets]+[(970,315)]
            lengths=[math.dist(a,b) for a,b in zip(pts,pts[1:])]
            at=sum(lengths[:i+1])/sum(lengths)
            t0=max(0,at-.004); t1=min(.999,at+.008); t2=min(.9999,at+.02)
            b += f'<path d="M{x} {y+23}V{y+4}" stroke="{SHOT}" stroke-width="2" opacity="0"><animate attributeName="opacity" values="0;0;1;0;0" keyTimes="0;{t0:.5f};{at:.5f};{t1:.5f};1" dur="24s" repeatCount="indefinite"/></path>'
            b += f'<circle cx="{x}" cy="{y}" r="10" fill="none" stroke="{SHOT}" opacity="0"><animate attributeName="opacity" values="0;0;1;0;0" keyTimes="0;{t0:.5f};{at:.5f};{t2:.5f};1" dur="24s" repeatCount="indefinite"/></circle>'
    b += text(36, 385, f'{total:,} contributions in the last year', 14, TEXT, 600)
    b += text(36, 410, f'{days[0][0]:%d %b %Y} — {days[-1][0]:%d %b %Y} / public GitHub calendar', 11, MUTED, 400, 'class="mono"')
    b += text(730, 385, 'LESS', 10, MUTED, 400, 'class="mono"')
    for i,c in enumerate(colors):
        b += f'<rect x="{770+i*22}" y="374" width="14" height="14" rx="0" fill="{c}"/>'
    b += text(889, 385, 'MORE', 10, MUTED, 400, 'class="mono"')
    return panel(b, 440, f'{total} contributions in the last year. '+('Animated rocket patrol. ' if animated else 'Static calendar. ')+'Each asteroid shows an actual contribution day; brightness indicates activity intensity.')


def fetch(url):
    request = urllib.request.Request(url, headers={'User-Agent': USER+'-profile-generator', 'Accept': 'application/vnd.github+json' if 'api.github.com' in url else 'text/html'})
    with urllib.request.urlopen(request, timeout=40) as response:
        return response.read().decode('utf-8')


def main():
    days,total = parse_calendar(fetch(f'https://github.com/users/{USER}/contributions'))
    if len(days) < 350 or (days[-1][0]-days[0][0]).days > 371:
        raise ValueError('Incomplete contribution calendar; keeping existing graphics')
    profile = json.loads(fetch(f'https://api.github.com/users/{USER}'))
    if profile.get('login','').lower() != USER.lower():
        raise ValueError('Unexpected profile response')
    body = text(36, 65, '$ github --stats', 14, RED, 600)
    for x,value,label in [(38,profile['public_repos'],'PUBLIC REPOSITORIES'),(360,profile['followers'],'FOLLOWERS'),(670,total,'YEARLY CONTRIBUTIONS')]:
        body += text(x, 119, f'{value:,}', 44, TEXT, 700)+text(x, 150, label, 11, MUTED, 500, 'class="mono" letter-spacing="1"')
    body += text(38, 177, f'SOURCE: GITHUB PUBLIC PROFILE / UPDATED {days[-1][0].isoformat()}', 10, MUTED, 400, 'class="mono"')
    files = {'hero.svg':render_hero(), 'telemetry.svg':panel(body,200,'Public GitHub metrics: '+str(profile['public_repos'])+' repositories, '+str(profile['followers'])+' followers, '+str(total)+' yearly contributions.'), 'contributions.svg':render_mission(days,total), 'contributions-static.svg':render_mission(days,total,False)}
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
