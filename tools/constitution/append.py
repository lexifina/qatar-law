"""Recreate constitution/1972/constitution-1972-0/: the Amended Provisional Constitution of 1972.

The permanent Constitution (dustur/, Article 150) repeals the Amended Provisional Constitution
of 1972 and keeps some of its rules in force for the interim. This script holds that text as
a reference, in the wording last in force (after Amiri Decision No. 16 of 1997, in force on
issue, 25 May 1997), one Markdown file per article plus the preamble.

Source: the Ministry of Justice legislation portal (Al Meezan), API
  https://api.moj.gov.qa/api/v1/Legislation/03f8d070-a579-45dd-a820-8b4000e2212c
  (article list: .../almawad-lookup; each article: /almawad/<id>), Arabic (Accept-Language: ar).
Of the 82 article records, 11 are superseded wordings (a cancellation date is set); the
record with no cancellation date is the last wording of each article.

Run from the repository root:
  python -X utf8 tools/constitution/append.py            write the files
  python -X utf8 tools/constitution/append.py --check    compare the files with the source
  python -X utf8 tools/constitution/append.py --commit   write the files and commit them
Standard library only.
"""
import html, json, os, re, subprocess, sys, time, urllib.request

API = 'https://api.moj.gov.qa/api/v1'
LEG = '03f8d070-a579-45dd-a820-8b4000e2212c'
OUT = 'constitution/1972/constitution-1972-0'
PAGE = 'https://almeezan.qa/legislations/constitution/1972/0/general'
H = {'User-Agent': 'Mozilla/5.0', 'Accept': 'application/json', 'Accept-Language': 'ar'}


def get(path):
    for n in range(4):
        try:
            req = urllib.request.Request(API + path, headers=H)
            return json.load(urllib.request.urlopen(req, timeout=60))['data']
        except Exception:
            if n == 3:
                raise
            time.sleep(5)


def clean(s):
    s = re.sub(r'(?i)<br\s*/?>|</p>', '\n', s or '')
    s = html.unescape(re.sub(r'<[^>]+>', '', s)).replace('\xa0', ' ').replace('\r', '')
    lines = [re.sub(r'[ \t]+', ' ', l).strip() for l in s.split('\n')]
    return '\n'.join(l for l in lines if l) + '\n'


def fetch():
    leg = get('/Legislation/' + LEG)
    items, page = [], 1
    while True:
        r = get(f'/Legislation/{LEG}/almawad-lookup?pageNumber={page}&pageSize=50')['data']
        items += r
        if len(r) < 50:
            break
        page += 1
    arts = {}
    for it in items:
        a = get('/almawad/' + it['id'])
        if a.get('cancelationDate'):
            continue
        n = int(a['number'])
        if n in arts:
            raise SystemExit(f'two current wordings of article {n}')
        arts[n] = clean(a['description'])
    pre = clean(leg['description'])
    # the record opens with the act's title line; the preamble starts at the basmala
    pre = pre[pre.index('بسم الله'):]
    return leg, pre, arts


def files(leg, pre, arts):
    out = {'preamble.md': pre}
    for n in sorted(arts):
        out[f'art-{n:03d}.md'] = arts[n]
    rows = ''.join(f'| مادة {n} | [art-{n:03d}.md](art-{n:03d}.md) |\n' for n in sorted(arts))
    out['README.md'] = (
        '# النظام الأساسي المؤقت المعدل (1972)\n\n'
        'Amended Provisional Constitution of the State of Qatar, issued 19 April 1972 '
        '(5 Rabi al-Awwal 1392 AH), Official Gazette Issue 5 of 1972. Repealed by the permanent '
        'Constitution (dustur/), whose Article 150 keeps some of its rules in force for the interim; '
        'held here as a reference text named by the Constitution.\n\n'
        f'Text: the wording last in force, after Amiri Decision No. 16 of 1997 (in force 1997-05-25); '
        f'{len(arts)} articles and the preamble. Articles 45, 51, 53, 60 and 64 open with the portal\'s own amendment note "(كما تعدلت بموجب ...)", kept as published. Official text: <{PAGE}> '
        f'(Ministry of Justice, Al Meezan; API record {LEG}). Retrieved 2026-12-10.\n\n'
        '| Provision | File |\n| --- | --- |\n| الديباجة | [preamble.md](preamble.md) |\n' + rows)
    return out


def main():
    leg, pre, arts = fetch()
    want = files(leg, pre, arts)
    if '--check' in sys.argv:
        ok = sum(open(os.path.join(OUT, f), encoding='utf8').read() == t for f, t in want.items()
                 if f != 'README.md' and os.path.exists(os.path.join(OUT, f)))
        print(f'{ok}/{len(want) - 1} match')
        return
    os.makedirs(OUT, exist_ok=True)
    for f, t in want.items():
        with open(os.path.join(OUT, f), 'w', encoding='utf8', newline='\n') as fh:
            fh.write(t)
    print(len(arts), 'articles written')
    if '--commit' in sys.argv:
        env = dict(os.environ, GIT_AUTHOR_NAME='Amiri Decision No. 16 of 1997',
                   GIT_AUTHOR_EMAIL='emiri-decision-1997-16@almeezan.invalid',
                   GIT_AUTHOR_DATE='1997-05-25T12:00:00+03:00')
        subprocess.check_call(['git', 'add', OUT, 'tools/constitution'], env=env)
        subprocess.check_call(['git', '-c', 'user.name=Lexifina', '-c', 'user.email=qatar-law@lexifina.com',
                               'commit', '-q', '-F', os.environ['MSG_FILE']], env=env)


if __name__ == '__main__':
    main()
