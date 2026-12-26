#!/usr/bin/env python3
"""Writes the pages that are not documentation (home, speed, "What is saQut", roadmap; both languages)
over those of Starlight in dist/. The Markdown files of these pages stay: the search index, llms.txt and
the `.md` addresses are made from them.

usage: python3 newdesign/build.py     the last step of `npm run build`
The measured times come from src/content/docs/benchmarks.md; nothing is typed twice.
"""
import hashlib
import html
import json
import re
import shutil
from pathlib import Path

import side_pages

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
DOCS = ROOT / 'src/content/docs'
OUT = ROOT / 'dist'
SITE = 'https://saqut.com'
LANGUAGES = ['C++', 'Rust', 'Go', 'Java', 'saQut', 'v1 JIT', 'v1 VM']
RAINBOW = ['#ff2e7e', '#ff5a58', '#ff8433', '#f5a30f', '#8fb52a', '#12b395', '#1f93cf', '#3f6bff', '#5d4df8', '#7b2ff0']


def plain(text):
    text = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', text)
    return text.replace('`', '').replace('\n', ' ')


def programs(folder):
    """The ten programs of the benchmark page: name, title, description, remark and times (ms)."""
    page = (DOCS / 'benchmarks.md').read_text()
    own = (DOCS / folder / 'benchmarks.md').read_text()
    pattern = r'\n## (\w+): ([^\n]+)\n\n(.*?)\n\n<div class="numbers">(.*?)</div>\n\n(.*?)\n\n'
    words = {m[1]: m for m in re.finditer(pattern, own, re.S)}
    result = []
    for m in re.finditer(pattern, page, re.S):
        rows = [row.split('|')[2].strip() for row in m[4].strip().split('\n') if row.startswith('| ')][1:]
        assert len(rows) == len(LANGUAGES), m[1]
        text = words[m[1]]
        result.append({'name': m[1], 'title': plain(text[2]), 'text': plain(text[3]), 'note': plain(text[5]),
                       'times': dict(zip(LANGUAGES, map(float, rows)))})
    assert len(result) == 10
    return result


def percentages():
    """saQut against C++ (= 100) for each program, from the first table of the benchmark page."""
    rows = re.findall(r'^\| \[(\w+)\]\([^)]*\) \|(.*)\|$', (DOCS / 'benchmarks.md').read_text(), re.M)
    values = {name: int(cells.split('|')[4].strip(' %')) for name, cells in rows}
    assert len(values) == 10
    return values


WORDS = re.compile(r'(?P<c>//[^\n]*)|(?P<s>"[^"\n]*")|(?P<k>\b(?:let|const|for|in|if|else|while|return|spawn|copy|move|struct|'
                   r'import|from|catch|yield|new|class|interface|implements|private|public|this|null|as)\b)|(?P<t>\b(?:int|double|decimal|string|void|channel|bool|opt)\b)|'
                   r'(?P<n>\b\d[\d.]*\b)')


def code(text):
    """saQut text as HTML. `{{name:words}}` puts the words into <span class="name">."""
    marks = []

    def keep(match):
        marks.append(f'<span class="{match[1]}">{code(match[2])}</span>')
        return f'\x00{chr(0xE000 + len(marks) - 1)}\x00'

    text = re.sub(r'\{\{(\w+):(.*?)\}\}', keep, text)
    parts, last = [], 0
    for match in WORDS.finditer(text):
        parts += [html.escape(text[last:match.start()], False),
                  f'<span class="{match.lastgroup}">{html.escape(match[0], False)}</span>']
        last = match.end()
    parts.append(html.escape(text[last:], False))
    return re.sub('\x00(.)\x00', lambda match: marks[ord(match[1]) - 0xE000], ''.join(parts))


THREADS = '''void square(jobs : channel<int>, results : channel<int>) {
    for (const n : int in jobs) {
        results.send(n * n);
    }
}

for (let i : int = 0; i < 4; i += 1) {
    spawn square(jobs, results);
}'''
MOVED = '''let numbers : channel<int[]> = channel<int[]>(1);
let list : int[] = [1, 2, 3];

numbers.send({{fix:copy }}list);
print({{bad:list}}.length);'''
SHELVES = [['http', 'json', 'net', 'regex', 'time', 'csv', 'random', 'math', 'url', 'process'],
           ['fs', 'map', 'xml', 'log', 'hash', 'encoding', 'serialize', 'path', 'terminal', 'buffer'],
           ['array', 'string', 'channel', 'mutex', 'atomic', 'toml', 'ini', 'dotenv', 'os', 'sys', 'cli']]
PAGES = {'array': 'array-members', 'string': 'string-members', 'channel': 'thread-members', 'mutex': 'thread-members',
         'atomic': 'thread-members', 'toml': 'config', 'ini': 'config', 'dotenv': 'config', 'cli': 'cli-module'}
VERSION = re.search(r'releases/download/v([^/]+)/', (DOCS / 'getting-started.md').read_text())[1]
INSTALL = f'''mkdir -p ~/.local/share ~/.local/bin && cd ~/.local/share
curl -LO https://github.com/saqutlang/saqut/releases/download/v{VERSION}/saqut-{VERSION}-linux-x86_64.tar.gz
tar -xzf saqut-{VERSION}-linux-x86_64.tar.gz
ln -sfn ~/.local/share/saqut-{VERSION}-linux-x86_64/bin/saqut ~/.local/bin/saqut'''
# the web server lets browsers keep these files for long, so a changed file needs a new address
VERSIONS = {name: hashlib.sha256((HERE / name).read_bytes()).hexdigest()[:8] for name in ('style.css', 'app.js')}
LENS = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5"/><path d="m15.5 15.5 5 5"/></svg>'


def logo(name, extra=''):
    """The logo in parts, so that the leaf can move by itself."""
    return f'''<svg {extra} viewBox="0 0 256 256" aria-hidden="true"><defs><linearGradient id="{name}a" gradientUnits="userSpaceOnUse" x1="40" y1="20" x2="200" y2="220"><stop stop-color="#ff2e7e"/><stop offset="1" stop-color="#ffb01f"/></linearGradient><linearGradient id="{name}b" gradientUnits="userSpaceOnUse" x1="160" y1="160" x2="240" y2="244"><stop stop-color="#7b2ff0"/><stop offset="1" stop-color="#3f6bff"/></linearGradient><mask id="{name}m" maskUnits="userSpaceOnUse" x="0" y="0" width="256" height="256"><path fill="#fff" d="M0 0H256V256H0Z"/><path fill="none" stroke="#000" stroke-width="26" stroke-linecap="round" transform="translate(112 114) scale(1.16) translate(-121 -120)" d="M156 82C146 66 124 60 106 66C82 74 80 102 102 112C118 119 130 119 142 126C164 138 158 166 136 173C116 179 96 172 86 156"/><path fill="none" stroke="#000" stroke-width="18" stroke-linejoin="round" d="M150 158C196 158 236 190 244 246C190 242 152 206 150 158Z"/></mask></defs><circle fill="#fff" cx="112" cy="116" r="70"/><circle mask="url(#{name}m)" fill="url(#{name}a)" cx="120" cy="120" r="106"/><g class="leaf-fly"><path class="leaf" fill="url(#{name}b)" d="M150 158C196 158 236 190 244 246C190 242 152 206 150 158Z"/></g></svg>'''


def lanes(names):
    rows = ''.join(f'<li class="lane{" us" if name == "saQut" else ""}" data-name="{name}"><span>{name}</span>'
                   '<span class="track"><span class="run"></span><span class="ms"></span></span></li>' for name in names)
    return f'<ul class="lanes">{rows}</ul>'


def duel(names, times):
    """Two or more bars that need no script."""
    best = min(times[name] for name in names)
    return ''.join(f'<li class="lane{" us" if name == "saQut" else ""}" style="--w:{best / times[name]:.3f}"><span>{name}</span>'
                   f'<span class="track"><span class="run"></span><span class="ms">{times[name]:.1f} ms</span></span></li>' for name in names)


def shell(t, body, page):
    here = f'/{t["folder"]}'
    other = f'/{"" if t["folder"] else "tr/"}{page}'
    title, about = t['titles'][page]
    return f'''<!doctype html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{about}">
<meta name="theme-color" content="#ffdbe6">
<link rel="canonical" href="{SITE}{here}{page}">
<link rel="alternate" hreflang="en" href="{SITE}/{page}">
<link rel="alternate" hreflang="tr" href="{SITE}/tr/{page}">
<link rel="alternate" hreflang="x-default" href="{SITE}/{page}">
<link rel="sitemap" href="/sitemap-index.xml">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon.ico" sizes="32x32">
<link rel="apple-touch-icon" href="/favicon-32.png">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{about}">
<meta property="og:type" content="website">
<meta property="og:url" content="{SITE}{here}{page}">
<meta property="og:locale" content="{t['lang']}">
<meta property="og:site_name" content="saQut">
<meta property="og:image" content="{SITE}/og-image.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{SITE}/og-image.png">
<link rel="stylesheet" href="/pages/style.css?v={VERSIONS["style.css"]}">
<script type="module" src="/pages/app.js?v={VERSIONS["app.js"]}"></script>
</head>
<body>
<a class="skip" href="#main">{t['skip']}</a>
<header class="bar">
<a class="home" href="{here}">{logo('n')}saQut</a>
<nav aria-label="{t['menu']}" style="display:contents">
<a class="wide" href="{here}what-is-saqut/">{t['know']}</a>
<a class="wide" href="{here}benchmarks/">{t['speed']}</a>
<a class="wide" href="{here}roadmap/">{t['roadmap']}</a>
<a href="{t['docs_url']}">{t['docs']}</a>
<a class="wide" href="https://github.com/saqutlang/saqut">GitHub</a>
</nav>
<button type="button" data-search aria-label="{t['search']}">{LENS}<span class="wide">{t['search']}</span></button>
<a href="{other}" hreflang="{'en' if t['folder'] else 'tr'}">{'EN' if t['folder'] else 'TR'}</a>
</header>
<main id="main">
{body}
</main>
<dialog aria-label="{t['search']}"><input type="search" placeholder="{t['ask']}" aria-label="{t['ask']}" autocomplete="off" spellcheck="false"><div id="found" aria-live="polite"></div></dialog>
</body>
</html>
'''


def foot(t):
    links = ''.join(f'<a href="{url}">{name}</a>' for name, url in t['foot'])
    return f'<footer class="foot">{links}</footer>'


def end(t):
    return f'''<section class="end"><div class="wrap"><h2>{t['s_end']}</h2><div class="gos"><a class="go first" href="../#install">{t['try']}</a></div>{foot(t)}</div></section>'''


def home(t, data):
    by_name = {program['name']: program['times'] for program in data}
    peers = ['saQut', 'C++', 'Rust', 'Go', 'Java']
    rounds = [{name: by_name[program][name] for name in peers} for program in ('fib', 'collatz')]
    ten = sorted(((value, name) for name, value in percentages().items()), reverse=True)
    bars = ''.join(f'<li style="--v:{value};--n:{n};--c:{RAINBOW[n]}"><span>{name}</span><span class="t"><i></i><b>{t["percent"](value)}</b></span></li>'
                   for n, (value, name) in enumerate(ten))
    factor = round(by_name['collatz']['v1 VM'] / by_name['collatz']['saQut'])
    dots = ''.join(f'<i style="--c:{RAINBOW[n * 10 // factor]}"></i>' for n in range(factor))
    order = sorted(range(48), key=lambda n: (n * 29) % 48)
    cells = ''.join(f'<i data-order="{order.index(n)}" style="--c:{RAINBOW[(n % 16) * 10 // 16]}"></i>' for n in range(48))
    balls = ''.join(f'<span class="ball" style="--c:{RAINBOW[n]}">{n + 1}</span>' for n in range(8))
    workers = ''.join(f'<span class="worker" style="--c:{RAINBOW[n]}">square</span>' for n in range(4))
    shelves = ''.join(
        f'<div class="shelf {side}">' + ''.join(
            f'<a href="{t["root"]}{PAGES.get(name, name)}/" style="--c:{["#ff7fae", "#ffa07f", "#ffc766", "#62dcc0", "#8fb0ff", "#c09bff"][(n + row * 2) % 6]}">{name}</a>'
            for n, name in enumerate(names)) + '</div>'
        for row, (side, names) in enumerate(zip('abc', SHELVES)))
    acts = lambda parts: '<div class="acts">' + ''.join(
        f'<div{" class=on" if n == 0 else ""}><h2>{title}</h2><p class="lead">{text}</p></div>' for n, (title, text) in enumerate(parts)) + '</div>'
    return shell(t, f'''
<section class="open" data-scene="open"><div class="stage"><canvas aria-hidden="true"></canvas>{logo('h', 'class="mark"')}
<div class="wrap words"><h1>{t['h1']}</h1><p class="lead">{t['lead']}</p><div class="gos"><a class="go first" href="#install">{t['try']}</a><a class="go next" href="what-is-saqut/">{t['know']}</a></div><p class="beta">{t['beta']}</p></div></div></section>

<section class="race" data-scene="race" data-rounds="{html.escape(json.dumps(rounds))}"><div class="stage"><div class="wrap">{acts(t['race'])}</div><div class="wrap">{lanes(peers)}</div></div></section>

<section class="rounds" data-scene="rounds"><div class="stage"><div class="wrap" style="display:grid;gap:1rem"><h2>{t['rounds'][0].format(factor)}</h2><p class="lead">{t['rounds'][1].format(factor)}</p></div>
<div class="wrap pair"><b>saQut 1</b><span class="one"></span><b>saQut 2</b><div class="dots" aria-hidden="true">{dots}</div></div></div></section>

<section class="ten wrap"><div style="display:grid;gap:1rem"><h2>{t['ten'][0]}</h2><p class="lead">{t['ten'][1]}</p></div>
<ul class="bars">{bars}<li class="line" aria-hidden="true"><span>C++</span></li></ul>
<div class="gos"><a class="go next" href="benchmarks/">{t['ten'][2]}</a></div></section>

<section class="flow" data-scene="flow"><div class="stage wrap"><div class="say"><h2>{t['flow'][0]}</h2><p class="lead">{t['flow'][1]}</p><pre class="code">{code(THREADS)}</pre></div>
<div class="plant" role="img" aria-label="{t['flow'][2]}"><span class="pipe">jobs</span>{workers}<span class="sum"><b>0</b><span>total</span></span>{balls}</div></div></section>

<section class="catch" data-scene="catch"><div class="stage wrap">{acts(t['catch'])}
<div><pre class="code light">{code(MOVED)}</pre><div class="said"><p class="err">error: `list` is used after it was moved by `send`<br>hint: write `copy` at the send to keep the value</p><p class="ok">3</p></div></div></div></section>

<section class="exact" data-scene="exact"><div class="wrap"><h2 class="sr">{t['exact'][0]}</h2><p class="noise">0.30000000000000004</p><p class="sumup" style="max-width:none">0.1 + 0.2 = <em>0.3</em></p><p class="lead">{t['exact'][1]}</p></div></section>

<section class="keep" data-scene="keep"><div class="stage"><div class="wrap" style="display:grid;gap:1rem"><h2>{t['keep'][0]}</h2><p class="lead">{t['keep'][1]}</p></div><div class="wrap"><div class="cells" aria-hidden="true">{cells}</div></div></div></section>

<section class="box" data-scene="box"><div class="wrap" style="display:grid;gap:1rem"><h2>{t['box'][0]}</h2><p class="lead">{t['box'][1]}</p></div>{shelves}</section>

<section class="end" id="install"><div class="wrap"><h2>{t['end'][0]}</h2><p class="lead">{t['end'][1]}</p><pre class="code" id="command">{html.escape(INSTALL)}</pre>
<div class="gos"><button class="go first" type="button" style="border:0;font:inherit;font-weight:700;cursor:pointer" data-copy="command">{t['end'][2]}</button><a class="go next" href="{t['root']}hello-world/">{t['end'][3]}</a></div>{foot(t)}</div></section>
''', '')


def speed(t, data):
    rows = ''.join(f'<button type="button" data-name="{program["name"]}" style="--c:{RAINBOW[n]}"><span>{program["name"]}</span><span class="field"><i></i><b></b></span></button>'
                   for n, program in enumerate(data))
    rivals = ''.join(f'<button type="button" data-against="{name}" aria-pressed="false">{name}</button>' for name in ['Go', 'Java', 'Rust', 'C++', 'v1 JIT', 'v1 VM'])
    names = ''.join(f'<button type="button" data-program="{program["name"]}" aria-pressed="false">{program["name"]}</button>' for program in data)
    by_name = {program['name']: program['times'] for program in data}
    wins = ''.join(f'<div><h3>{title}</h3><ul class="lanes">{duel(["saQut", rival], by_name[name])}</ul></div>'
                   for name, rival, title in t['wins'])
    if t['lang'] == 'tr':
        wins = re.sub(r'(\d)\.(\d ms)', r'\1,\2', wins)
    how = ''.join(f'<div><dt>{name}</dt><dd>{text}</dd></div>' for name, text in t['how'][2])
    return shell(t, f'''
<section class="top"><div class="wrap"><h1>{t['s_top'][0]}</h1><p class="lead">{t['s_top'][1]}</p><div class="wins">{wins}</div></div></section>
<section class="block wrap" data-speed><h2>{t['s_duel'][0]}</h2><p class="lead">{t['s_duel'][1]}</p><div class="pick" role="group" aria-label="{t['s_duel'][0]}">{rivals}</div>
<div class="duel"><div class="axis"></div>{rows}</div></section>
<section class="block wrap"><h2>{t['s_one']}</h2><div class="pick" role="group" aria-label="{t['s_one']}">{names}</div>
<div class="detail"><div><h3></h3><p class="what"></p><p class="note lead"></p></div>{lanes(LANGUAGES)}</div></section>
<section class="how"><div class="block wrap"><h2>{t['how'][0]}</h2><p class="lead">{t['how'][1]}</p><dl>{how}</dl><div class="gos"><a class="go next" href="{t['root']}benchmarks/programs/">{t['how'][3]}</a><a class="go next" href="https://github.com/saqutlang/saqut/tree/v2/benchmark">{t['how'][4]}</a></div></div></section>
{end(t)}
<script type="application/json" id="programs">{json.dumps(data, ensure_ascii=False)}</script>
''', 'benchmarks/')


TR = {
    'lang': 'tr', 'folder': 'tr/', 'root': '/tr/', 'percent': lambda value: f'%{value}',
    'titles': {'': ('saQut: sistem dili, yüksek seviye rahatlığında', 'saQut, Linux için statik tipli, makine koduna derlenen bir programlama dilidir. GC yoktur.'),
               'benchmarks/': ('saQut ne kadar hızlı?', 'On program, yedi ölçüm: saQut; C++, Rust, Go ve Java ile karşılaştırıldı.')},
    'skip': 'İçeriğe geç', 'menu': 'Ana menü', 'speed': 'Hız', 'roadmap': 'Yol haritası', 'docs': 'Belgeler', 'docs_url': '/tr/getting-started/',
    'search': 'Ara', 'ask': 'Belgelerde ara',
    'h1': 'Sistem dili, yüksek seviye rahatlığında.',
    'lead': 'saQut makine koduna derlenir. Belleği kendisi toplar ama GC duraksaması yoktur. Thread, HTTP ve JSON içindedir.',
    'try': 'Bugün dene', 'know': 'saQut nedir?', 'beta': 'saQut 2 beta aşamasında. Linux x86-64 için.',
    'race': [('Fonksiyon çağrısında C++ ile yan yana.', 'Özyinelemeli Fibonacci, yaklaşık 30 milyon çağrı. Çubuk uzadıkça program hızlanır.'),
             ('Tam sayı hesabında Go’nun ve Java’nın iki katı.', 'En uzun Collatz zinciri, 300.000 başlangıç sayısı.')],
    'rounds': ('Eski saQut bir tur atarken yenisi {} tur atar.', 'Collatz programı, aynı bilgisayar. Üstte saQut 1’in yorumlayıcısı, altta makine koduna derleyen saQut 2.'),
    'ten': ('On programın hepsi burada.', 'Kesik çizgi C++’ın hızı. Çizgiyi geçen program C++’tan hızlıdır. En zayıf sonuç matris çarpımında; onu da gizlemiyoruz.', 'Hız sayfasını aç'),
    'flow': ('İşi bölmek için tek kelime: spawn.', 'Dört green thread aynı kanaldan iş alır, sonucu öbür kanala bırakır. async yok, await yok.', 'Sekiz sayı dört thread’e dağılır, kareleri toplanır: 204.'),
    'catch': [('Listeyi başka bir thread’e gönder.', 'Göndermek taşımaktır: liste artık alıcınındır.'),
              ('Hâlâ sende sanırsan derleyici durdurur.', 'Program çalışmadan, tam o satırda.'),
              ('Sende de kalsın istiyorsan söyle.', 'Tek kelime: copy. Şimdi derlenir ve çalışır.')],
    'exact': ('Kuruşu kaybetmeyen sayılar', 'Üstteki, birçok dilde bu toplamın verdiği sonuç. saQut’ta para hesabı için decimal vardır: 0.3, tam 0.3’tür.'),
    'keep': ('Bellek, iş biter bitmez boşalır.', 'Bir nesneyi son kullanan bıraktığı anda nesne gider; free yazmazsın. Birbirini gösteren nesneleri döngü toplayıcı temizler.'),
    'box': ('Kütüphane aramadan başla.', 'Web sunucusundan düzenli ifadelere kadar hepsi derleyiciyle birlikte gelir. Bir ada dokun, sayfası açılsın.'),
    'end': ('Bugün dene.', 'Derleyici, bağlayıcı ya da LLVM kurman gerekmez. Dört satırı uçbirime yapıştır.', 'Komutu kopyala', 'İlk programını yaz'),
    'foot': [('Belgeler', '/tr/getting-started/'), ('saQut nedir?', '/tr/what-is-saqut/'), ('Hız', '/tr/benchmarks/'), ('Yol haritası', '/tr/roadmap/'), ('GitHub', 'https://github.com/saqutlang/saqut'), ('MIT lisansı', 'https://github.com/saqutlang/saqut/blob/v2/LICENSE')],
    's_top': ('Yüksek seviye rahatlığı, makine hızı.', 'Üç işte saQut’un gücü, hemen altında on programın tamamı. Çubuk uzadıkça program hızlanır.'),
    'wins': [('collatz', 'Go', 'Tam sayı hesabında Go’nun 2 katı'), ('binarytrees', 'C++', 'Milyonlarca küçük nesnede C++’ın 1,5 katı'), ('fib', 'C++', 'Fonksiyon çağrısında C++ ile yan yana')],
    's_duel': ('Rakibini seç.', 'Sağa uzanan renkli çubuk saQut’un, sola uzanan gri çubuk rakibin kaç kat hızlı olduğunu gösterir. Ölçek logaritmiktir. Dizi döngülerinde, en çok da matmul’da saQut geride. Programa dokununca ayrıntısı açılır.'),
    's_one': 'Bir programa yakından bak.',
    'how': ('Nasıl ölçtük?', 'On programın geometrik ortalamasında saQut 2, C++’ın 1,34 katı sürer; Go 1,32, Java 1,03, Rust 1,01 katı.',
            [('İşlemci', 'Intel Core i5-10200H'), ('Tarih ve sürüm', '23 Aralık 2026, saQut 2.0.0-alpha'), ('Tekrar', '7 tur, ilk 2’si atılır, ortanca alınır'),
             ('Süreye dahil olmayan', 'Başlangıç ve derleme'), ('C++ ve Rust', '-O3, bu işlemciye özel kod'), ('Thread', 'Her dilde tek thread')],
            'Yöntem ve kodlar', 'Kendin ölç'),
    's_end': 'Kendi programında gör.',
}
EN = {
    'lang': 'en', 'folder': '', 'root': '/', 'percent': lambda value: f'{value}%',
    'titles': {'': ('saQut: a systems language with high-level comfort', 'saQut is a statically typed language for Linux that compiles to machine code. It has no garbage collector pauses.'),
               'benchmarks/': ('How fast is saQut?', 'Ten programs, seven measurements: saQut compared with C++, Rust, Go and Java.')},
    'skip': 'Skip to content', 'menu': 'Main menu', 'speed': 'Speed', 'roadmap': 'Roadmap', 'docs': 'Docs', 'docs_url': '/getting-started/',
    'search': 'Search', 'ask': 'Search the documentation',
    'h1': 'A systems language with <span>high-level</span> comfort.',
    'lead': 'saQut compiles to machine code. It frees memory for you, without garbage collector pauses. Threads, HTTP and JSON are built in.',
    'try': 'Try it today', 'know': 'What is saQut?', 'beta': 'saQut 2 is in beta. For Linux x86-64.',
    'race': [('Side by side with C++ in function calls.', 'Recursive Fibonacci, about 30 million calls. The longer the bar, the faster the program.'),
             ('Twice as fast as Go and Java in integer math.', 'The longest Collatz chain among 300,000 starting numbers.')],
    'rounds': ('The new saQut runs {} laps while the old one runs one.', 'The Collatz program on the same computer. Above, the interpreter of saQut 1; below, saQut 2, which compiles to machine code.'),
    'ten': ('Here are all ten programs.', 'The dashed line is the speed of C++. A bar that crosses it beats C++. Matrix multiplication is our weakest result, and it stays on the chart.', 'Open the speed page'),
    'flow': ('One word to split the work: spawn.', 'Four green threads take jobs from one channel and put results into another. No async, no await.', 'Eight numbers go to four threads and their squares add up to 204.'),
    'catch': [('Send a list to another thread.', 'Sending means moving: the list now belongs to the receiver.'),
              ('Use it again and the compiler stops you.', 'Before the program runs, on that very line.'),
              ('Want to keep it? Say so.', 'One word: copy. Now it compiles and runs.')],
    'exact': ('Numbers that do not lose a cent', 'The number above is what many languages give for this sum. saQut has decimal for money: 0.3 is exactly 0.3.'),
    'keep': ('Memory is freed the moment you are done.', 'An object goes away when its last user lets go, and you never write free. Objects that point at each other are cleaned up by the cycle collector.'),
    'box': ('Start without hunting for libraries.', 'From a web server to regular expressions, everything comes with the compiler. Pick a name to open its page.'),
    'end': ('Try it today.', 'You do not need to install a compiler, a linker or LLVM. Paste these four lines into a terminal.', 'Copy the command', 'Write your first program'),
    'foot': [('Documentation', '/getting-started/'), ('What is saQut?', '/what-is-saqut/'), ('Speed', '/benchmarks/'), ('Roadmap', '/roadmap/'), ('GitHub', 'https://github.com/saqutlang/saqut'), ('MIT licence', 'https://github.com/saqutlang/saqut/blob/v2/LICENSE')],
    's_top': ('High-level comfort at machine speed.', 'Three jobs where saQut is strong, and all ten programs right below. The longer the bar, the faster the program.'),
    'wins': [('collatz', 'Go', 'Twice as fast as Go in integer math'), ('binarytrees', 'C++', '1.5 times as fast as C++ with millions of small objects'), ('fib', 'C++', 'Side by side with C++ in function calls')],
    's_duel': ('Pick a rival.', 'A coloured bar to the right shows how many times faster saQut is, a grey bar to the left how many times faster the rival is. The scale is logarithmic. In loops over arrays, matmul above all, saQut trails. Pick a program for its details.'),
    's_one': 'Look closely at one program.',
    'how': ('How we measured', 'In the geometric mean of the ten programs, saQut 2 takes 1.34 times as long as C++; Go takes 1.32, Java 1.03 and Rust 1.01.',
            [('Processor', 'Intel Core i5-10200H'), ('Date and version', '23 December 2026, saQut 2.0.0-alpha'), ('Repeats', '7 rounds, the first 2 dropped, then the median'),
             ('Not counted', 'Start-up and compilation'), ('C++ and Rust', '-O3, code for this very processor'), ('Threads', 'One thread in every language')],
            'Method and code', 'Measure it yourself'),
    's_end': 'See it in your own program.',
}


def main():
    for t, side in ((TR, side_pages.TR), (EN, side_pages.EN)):
        data = programs(t['folder'])
        folder = OUT / t['folder']
        (folder / 'benchmarks').mkdir(exist_ok=True)
        (folder / 'index.html').write_text(home(t, data))
        (folder / 'benchmarks/index.html').write_text(speed(t, data))
        for page, words in side.items():
            t['titles'][page] = words['titles']
            body = side_pages.what(words, code, end(t)) if page == 'what-is-saqut/' else side_pages.roadmap(words, code, end(t), RAINBOW)
            (folder / page / 'index.html').write_text(shell(t, body, page))
    for name in ('style.css', 'app.js'):
        (OUT / 'pages').mkdir(exist_ok=True)
        shutil.copyfile(HERE / name, OUT / 'pages' / name)


if __name__ == '__main__':
    main()
