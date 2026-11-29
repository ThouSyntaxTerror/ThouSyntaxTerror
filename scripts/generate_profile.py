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
CYAN, GOLD, TEXT, MUTED = '#67e8f9', '#f6cf79', '#edf4ff', '#99abc5'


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
    stars = ''.join(f'<circle cx="{(i * 137 + 53) % 990}" cy="{(i * 67 + 19) % height}" r="{0.6 + i % 3 * .3}" fill="#b9d8ff" opacity="{.12 + i % 4 * .06}"/>' for i in range(50))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="{height}" viewBox="0 0 1000 {height}" role="img" aria-labelledby="title">
<title id="title">{escape(label)}</title>
<defs><linearGradient id="bg" x2="1" y2="1"><stop stop-color="#101c34"/><stop offset="1" stop-color="#060b16"/></linearGradient><radialGradient id="sun"><stop stop-color="#fff0bc"/><stop offset=".5" stop-color="#f6cf79"/><stop offset="1" stop-color="#b47836"/></radialGradient></defs>
<style>text{{font-family:Segoe UI,Arial,sans-serif}}.mono{{font-family:Consolas,monospace}}</style>
<rect x=".5" y=".5" width="999" height="{height-1}" rx="22" fill="url(#bg)" stroke="#263958"/>{stars}{body}</svg>'''


def render_hero():
    b = text(42, 48, 'PERSONAL FLIGHT LOG / 001', 12, CYAN, 600, 'class="mono" letter-spacing="2"')
    b += text(42, 119, 'Atharv More', 53, TEXT, 700)
    b += text(44, 152, '@ThouSyntaxTerror', 18, MUTED, 400, 'class="mono"')
    b += text(44, 204, 'Practical software.', 27, TEXT, 600)
    b += text(44, 240, 'Curiosity beyond the interface.', 27, TEXT, 600)
    b += '<path d="M44 269H398" stroke="#2d4563"/>'
    b += text(44, 303, 'FULL STACK   /   LOCAL AI   /   GEOSPATIAL', 12, GOLD, 600, 'class="mono" letter-spacing="1"')
    for rx, ry in [(94, 42), (153, 78), (208, 117)]:
        b += f'<ellipse cx="745" cy="177" rx="{rx}" ry="{ry}" transform="rotate(-24 745 177)" fill="none" stroke="#354965" stroke-dasharray="3 7"/>'
    b += '<circle cx="745" cy="177" r="34" fill="url(#sun)"/><circle cx="745" cy="177" r="49" fill="none" stroke="#f6cf79" opacity=".12"/>'
    for x,y,r,c,title in [(674,153,13,CYAN,'BUILD'),(848,186,17,'#a99aff','LEARN'),(605,257,10,'#f6cf79','EXPLORE')]:
        b += f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>' + text(x+20,y+5,title,10,MUTED,600,'class="mono"')
    b += text(714, 183, 'AM', 22, '#30210e', 700)
    return panel(b, 350, 'Atharv More — full stack, local AI, and geospatial development. Orbital profile illustration.')


PROJECTS = [
    ('johnson', '01', 'JOHNSON', 'Operations, mapped.',
     ['Lift installation planning with job tracking,', 'field maps and document based workflows.'],
     'Next.js / React / TypeScript / Supabase', 'Leaflet / PDF.js', CYAN),
    ('scaffold', '02', 'SCAFFOLDAI', 'Better questions. Deeper reasoning.',
     ['A local Socratic tutor with course retrieval,', 'progressive hints and source citations.'],
     'Python / Streamlit / Ollama / FAISS', 'Sentence Transformers / SQLite', '#b6a4ff'),
    ('nightlight', '03', 'NIGHTLIGHT', 'Looking for signals after dark.',
     ['Inferentia hackathon: satellite nightlight analysis', 'to investigate rural power reliability.'],
     'Python / NumPy / Pandas', 'NASA Black Marble / Leaflet', GOLD),
    ('pathsnap', '04', 'PATHSNAP', 'From noisy GPS to road routes.',
     ['Route reconstruction with candidate scoring,', 'model comparison and Viterbi decoding.'],
     'Python / scikit-learn / Optuna', 'FastAPI / HMM / Viterbi', '#85deae'),
]


def render_project(project):
    slug, number, name, subtitle, lines, stack1, stack2, accent = project
    b = '<path d="M38 40V238" stroke="'+accent+'" stroke-width="3"/>'
    b += text(62, 52, 'MISSION '+number+' / '+('PUBLIC SOURCE' if slug == 'pathsnap' else 'PRIVATE SOURCE'), 11, accent, 600, 'class="mono" letter-spacing="2"')
    b += text(62, 96, name, 31, TEXT, 700)
    b += text(62, 127, subtitle, 19, accent, 500)
    for i,line in enumerate(lines):
        b += text(62, 164+i*23, line, 17, MUTED)
    b += text(62, 224, stack1, 13, TEXT, 500, 'class="mono"')
    b += text(62, 246, stack2, 13, MUTED, 400, 'class="mono"')
    b += f'<circle cx="867" cy="133" r="53" fill="none" stroke="{accent}" opacity=".3"/><ellipse cx="867" cy="133" rx="86" ry="26" transform="rotate(-30 867 133)" fill="none" stroke="{accent}" opacity=".45"/><circle cx="867" cy="133" r="22" fill="{accent}" opacity=".85"/>'
    return panel(b, 280, name+': '+subtitle+' '+' '.join(lines)+' '+stack1+'; '+stack2)


def render_mission(days, total, animated=True):
    start = days[0][0] - timedelta(days=(days[0][0].weekday()+1)%7)
    colors = ['#15223a', '#244d65', '#267f96', '#37b8ce', CYAN]
    b = text(36, 43, 'CONTRIBUTION MISSION', 13, CYAN, 600, 'class="mono" letter-spacing="2"')
    b += text(36, 76, 'Small signals. Sustained momentum.', 24, TEXT, 600)
    b += text(36, 104, 'A rocket patrol through my real GitHub contribution calendar.', 14, MUTED)
    active = []
    for day,level in days:
        offset = (day-start).days
        x,y = 57+offset//7*17, 151+offset%7*23
        b += f'<rect x="{x}" y="{y}" width="12" height="12" rx="3" fill="{colors[level]}"><title>{day.isoformat()}: contribution intensity {level}/4</title></rect>'
        if level:
            active.append((x+6,y+6))
            b += f'<path d="M{x+3} {y+1}l7 1 3 6-5 5-7-3-2-5Z" fill="{colors[level]}" stroke="#a5efff" stroke-opacity=".3"/>'
    # shortcut: cap the flight at 18 targets to keep the SVG small; raise for a longer animation.
    targets = active[-18:]
    if animated and targets:
        path = 'M25 315 ' + ' '.join(f'L{x} {y+36}' for x,y in targets) + ' L970 315'
        b += f'<g><animateMotion dur="24s" repeatCount="indefinite" path="{path}" calcMode="linear"/><path d="M-6 15L0 26L6 15" fill="{GOLD}"><animate attributeName="opacity" values="1;.35;1" dur=".25s" repeatCount="indefinite"/></path><path d="M0-13C-9-4-7 8-5 15H5C7 8 9-4 0-13Z" fill="#e7f5ff"/><path d="M-5 3L-12 16L-5 12M5 3L12 16L5 12" fill="{CYAN}"/><circle cy="0" r="3" fill="#112f4e"/></g>'
        for i,(x,y) in enumerate(targets):
            # Distance along the same piecewise-linear flight gives the actual arrival time.
            pts=[(25,315)]+[(a,b+36) for a,b in targets]+[(970,315)]
            lengths=[math.dist(a,b) for a,b in zip(pts,pts[1:])]
            at=sum(lengths[:i+1])/sum(lengths)
            t0=max(0,at-.004); t1=min(.999,at+.008); t2=min(.9999,at+.02)
            b += f'<path d="M{x} {y+23}V{y+4}" stroke="{GOLD}" stroke-width="2" opacity="0"><animate attributeName="opacity" values="0;0;1;0;0" keyTimes="0;{t0:.5f};{at:.5f};{t1:.5f};1" dur="24s" repeatCount="indefinite"/></path>'
            b += f'<circle cx="{x}" cy="{y}" r="10" fill="none" stroke="{GOLD}" opacity="0"><animate attributeName="opacity" values="0;0;1;0;0" keyTimes="0;{t0:.5f};{at:.5f};{t2:.5f};1" dur="24s" repeatCount="indefinite"/></circle>'
    b += text(36, 385, f'{total:,} contributions in the last year', 14, TEXT, 600)
    b += text(36, 410, f'{days[0][0]:%d %b %Y} — {days[-1][0]:%d %b %Y} / public GitHub calendar', 11, MUTED, 400, 'class="mono"')
    b += text(730, 385, 'LESS', 10, MUTED, 400, 'class="mono"')
    for i,c in enumerate(colors):
        b += f'<rect x="{770+i*22}" y="374" width="14" height="14" rx="3" fill="{c}"/>'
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
    body = text(36, 43, 'PUBLIC TELEMETRY', 12, CYAN, 600, 'class="mono" letter-spacing="2"')
    for x,value,label in [(38,profile['public_repos'],'PUBLIC REPOSITORIES'),(360,profile['followers'],'FOLLOWERS'),(670,total,'YEARLY CONTRIBUTIONS')]:
        body += text(x, 108, f'{value:,}', 44, TEXT, 700)+text(x, 141, label, 11, MUTED, 500, 'class="mono" letter-spacing="1"')
    body += text(38, 177, f'SOURCE: GITHUB PUBLIC PROFILE / UPDATED {days[-1][0].isoformat()}', 10, MUTED, 400, 'class="mono"')
    files = {'hero.svg':render_hero(), 'telemetry.svg':panel(body,200,'Public GitHub metrics: '+str(profile['public_repos'])+' repositories, '+str(profile['followers'])+' followers, '+str(total)+' yearly contributions.'), 'contributions.svg':render_mission(days,total), 'contributions-static.svg':render_mission(days,total,False)}
    files.update({p[0]+'.svg':render_project(p) for p in PROJECTS})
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
