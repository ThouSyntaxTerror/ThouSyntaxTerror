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

    b = text(36, 63, 'FLIGHT RECORDER / 01', 11, RED, 600, 'letter-spacing="2"')
    b += text(36, 104, 'ASTEROID SWEEP', 32, TEXT, 700)
    b += text(37, 132, 'One year of building. One flight through the debris.', 12, MUTED)
    b += text(765, 66, 'DAILY SYNC / GITHUB', 11, MUTED)
    b += text(765, 92, f'{len(active):03d} ACTIVE DAYS', 15, RED, 600)
    b += text(765, 115, f'{count:02d} SWEEP TARGETS', 11, MUTED)
    b += '<path d="M36 169V155H52M948 155H964V169M36 377V393H52M948 393H964V377" fill="none" stroke="#8e2929"/>'
    for row, label in enumerate('SMTWTFS'):
        b += text(39, 185+row*22, label, 8, '#666666')
    for day,level,x,y in cells:
        if day.day == 1:
            b += text(x-6, 163, day.strftime('%b').upper(), 9, MUTED)
        b += f'<rect x="{x-6}" y="{y-6}" width="12" height="12" fill="#161616"><title>{day.isoformat()}: contribution intensity {level}/4</title></rect>'
        if not level:
            continue
        at = arrival.get(day)
        hit = animated and at is not None
        b += f'<g'+(f' data-hit-date="{day.isoformat()}"' if hit else '')+'>'
        if hit:
            b += f'<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;{at:.6f};{min(.999999,at+.001):.6f};1" dur="22s" repeatCount="indefinite"/>'
        b += f'<path d="M{x-3} {y-6}l7 1 3 6-5 5-7-3-2-5Z" fill="{colors[level]}" stroke="#ff8585" stroke-opacity=".4"/></g>'

    if animated and targets:
        b += f'<path d="{flight}" fill="none" stroke="#592323" stroke-width="1" stroke-dasharray="2 7"/>'
        ship = f'<path d="M0-13L4-5L4 4L12 15L3 12V17H-3V12L-12 15L-4 4V-5Z" fill="{TEXT}"/><path d="M-3 15L0 27L3 15" fill="{RED}"><animate attributeName="opacity" values="1;.35;1" dur=".3s" repeatCount="indefinite"/></path><path d="M0-4L2 3H-2Z" fill="{RED}"/>'
        b += f'<g><animateMotion path="{flight}" dur="22s" repeatCount="indefinite" calcMode="linear"/>{ship}</g>'
        for i,(day,level,x,y) in enumerate(targets):
            at = arrival[day]
            pre, after = at-.004, min(.999999, at+.028)
            times = f'0;{pre:.6f};{at:.6f};{after:.6f};1'
            b += f'<path d="M{x} {y+23}V{y+2}" stroke="{SHOT}" stroke-width="2" opacity="0"><animate attributeName="opacity" values="0;0;1;0;0" keyTimes="{times}" dur="22s" repeatCount="indefinite"/></path>'
            b += f'<g opacity="0"><animate attributeName="opacity" values="0;0;1;0;0" keyTimes="{times}" dur="22s" repeatCount="indefinite"/>'
            b += f'<path d="M{x-13} {y}h6M{x+7} {y}h6M{x} {y-13}v6M{x} {y+7}v6" stroke="{SHOT}"/>'
            for dx,dy in [(-16,-15),(17,-12),(-14,16),(15,18)]:
                b += f'<g><animateTransform attributeName="transform" type="translate" values="0 0;0 0;{dx} {dy};{dx} {dy}" keyTimes="0;{at:.6f};{after:.6f};1" dur="22s" repeatCount="indefinite"/><path d="M{x-2} {y-2}l4 1-1 4-3-1Z" fill="{SHOT}"/></g>'
            b += '</g>'
            b += f'<text x="57" y="418" fill="{RED}" font-size="11" opacity="0">HIT {i+1:02d}/{count:02d} / {day.isoformat()}<animate attributeName="opacity" values="0;0;1;0;0" keyTimes="{times}" dur="22s" repeatCount="indefinite"/></text>'
    b += text(36, 450, f'{total:,} contributions in the last year', 14, TEXT, 600)
    b += text(36, 478, f'{days[0][0]:%d %b %Y} — {days[-1][0]:%d %b %Y} / contribution intensity', 10, MUTED)
    b += text(730, 450, 'LESS', 10, MUTED)
    for i,c in enumerate(colors):
        b += f'<rect x="{770+i*22}" y="439" width="14" height="14" fill="{c}"/>'
    b += text(889, 450, 'MORE', 10, MUTED)
    return panel(b, 500, f'{total} contributions in the last year. '+('Animated asteroid sweep with rocket shots and fragments. ' if animated else 'Static activity archive. ')+'Every cell is a real contribution day; brightness indicates activity intensity. The flight samples up to 18 active days.')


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
