"""The pages "What is saQut" and "Roadmap" (newdesign/build.py): their words, examples and HTML.

usage: python3 newdesign/side_pages.py <saqut>     runs every example of the tour and compares its output
"""
import re
import subprocess
import sys
import tempfile
from pathlib import Path

# (declarations, statements of main, output)
TOUR = [
    ('struct User {\n    name : string;\n    age : int;\n}',
     'let users : User[] = [\n    {name = "Ada", age = 36},\n    {name = "Linus", age = 21}\n];\nfor (const user : User in users) {\n    print(user.name);\n}', 'Ada\nLinus'),
    ('interface Shape {\n    double area();\n}\n\nclass Square implements Shape {\n    private side : double;\n\n    public Square(side : double) {\n        this.side = side;\n    }\n\n'
     '    public double area() {\n        return this.side * this.side;\n    }\n}', 'let shape : Shape = new Square(1.5);\nprint(shape.area());', '2.25'),
    ('', 'let nickname : opt<string> = null;\n\nprint(nickname ?? "no nickname");', 'no nickname'),
    ('', 'let age : int = int.parse("ten") catch e {\n    print("that is not a number");\n    yield 0;\n};\n\nprint(age);', 'that is not a number\n0'),
    ('', 'let price : double = 9.75;\nlet whole : int = price as int;\n\nprint(whole);', '9'),
]

TR = {
    'what-is-saqut/': {
        'titles': ('saQut nedir?', 'saQut; struct, sınıf, generic ve green thread içeren, Linux için derlenen bir programlama dilidir.'),
        'top': ('Okuması kolay, makineye yakın.', 'saQut, Linux için statik tipli bir dildir. Dosyanı yazarsın, saqut run dersin, LLVM onu makine koduna çevirir.'),
        'tour': [('Verini adıyla anlat.', 'Struct alanlarını sen yazarsın, eksik ya da yanlış tipte alan derlenmez.'),
                 ('Büyüyünce sınıflara böl.', 'Tekli kalıtım, interface ve generic’ler var.'),
                 ('Boş değer sürpriz yapmaz.', 'Yalnız opt olan bir değer boş olabilir, onu da kullanmadan önce sorarsın.'),
                 ('Hatayı görmezden gelemezsin.', 'Başarısız olabilen fonksiyon Result döndürür. Ne yapılacağına çağıran karar verir.'),
                 ('Sayılar kendi kendine değişmez.', 'Dönüşümü as ile sen yazarsın. Küsurat sessizce kaybolmaz.')],
        'status': ('Bugün ne durumda?', '“Kararlı”, yazılmış ve testlerle kapsanmış demek. Sözdizimi beta boyunca değişebilir.'),
        'groups': [('Kararlı', 'mint', ['Struct', 'Sınıf', 'Interface', 'Enum', 'Generic', 'Lambda', 'Modül', 'opt ve Result', 'Sınır denetimleri', 'Referans sayımı', 'weak', 'Metin ve diziler', 'decimal', 'Matematik']),
                   ('Beta', 'blue', ['Green thread', 'Kanal', 'mutex ve atomic', 'VS Code eklentisi', 'Dil sunucusu', 'Hata ayıklayıcı', 'Dosyalar', 'Zaman', 'Süreçler', 'Map ve Set', 'JSON, CSV, XML', 'Düzenli ifadeler', 'TCP ve HTTP']),
                   ('Deneysel', 'ember', ['Tek başına çalışan program', 'gdb ve lldb bilgisi']),
                   ('Sırada', 'violet', ['C kütüphanesi çağırma', 'Tek dosyalık kurulum'])],
        'next': 'Yol haritasını gör'},
    'roadmap/': {
        'titles': ('saQut yol haritası', 'saQut bugün neler yapabiliyor, sırada ne var.'),
        'top': ('Bugün bunlar var. Yol uzuyor.', 'saQut 2.0 beta ile bugün kullanabileceklerin ve biraz beklersen eklenecekler.'),
        'today': [('Dil', ['LLVM ile makine kodu', 'Sınıflar ve interface’ler', 'Generic’ler', 'Result ile hatalar', 'Referans sayımı']),
                  ('Thread’ler', ['Green thread’ler', 'Kanallar', 'Kilitler ve atomikler']),
                  ('Kütüphane', ['Map ve Set', 'TCP ve HTTP', 'JSON, XML, CSV', 'INI, dotenv, TOML', 'Düzenli ifadeler', 'Takvim ve saat dilimleri', 'Özetler ve kodlamalar', 'Serileştirme', 'Günlük']),
                  ('Araçlar', ['Tek dosyalık program: build', 'Hangi fonksiyon süre alıyor: bench --profile', 'Neyi hızlandırdı: ir --why'])],
        'road': 'Sırada',
        'later': 'Daha sonra',
        'stops': [('C kütüphanelerini kullanma', 'Sisteminde kurulu kütüphaneleri saQut kodundan çağırırsın.'),
                  ('İlk hazır kütüphaneler', 'Sıkıştırma için zlib, özetler için OpenSSL.'),
                  ('SQLite', 'Verini tek dosyalık bir veritabanında, sunucu çalıştırmadan saklarsın.'),
                  ('HTTPS', 'Şifreli web bağlantıları, doğrudan saQut’un içinden.'),
                  ('Yapay zekâ araçları için MCP sunucusu', 'Yardımcın, projendeki fonksiyonları dosyaları baştan sona okumadan bulur.'),
                  ('Getter ve setter', 'Sınıfta bir metodu alan gibi okuyup yazarsın.'),
                  ('Editörde yeniden adlandırma', 'Adı bir kez değiştirirsin, bütün dosyalarda değişir.')],
        'more': [('Linter', 'Çalışan ama sonradan başını ağrıtacak kodu gösterir.'), ('Formatter', 'Kodu tek komutla aynı düzene sokar.'),
                 ('Paket yöneticisi', 'Başkalarının saQut kütüphanelerini projene eklersin.'), ('Birleşik tipler', 'Bir değişken birkaç tipten biri olabilir.'),
                 ('defer', 'Fonksiyon nasıl biterse bitsin, sonunda çalışacak işi baştan yazarsın.'), ('UDP', 'Oyun ve canlı yayın için hızlı, kısa iletiler.'),
                 ('Daha hızlı derleme', 'Standart kütüphane her seferinde yeniden derlenmez.'), ('Grafikli iyileştirme özeti', 'Hangi fonksiyonun ne kadar iyileştiğini tek bakışta görürsün.')],
        'past': ('Buraya nasıl geldik?', [('0.8.0', 'İlk açık önizleme'), ('0.9.4', 'Deneysel JIT’te try/catch'), ('1.0.0', 'İlk kararlı sürüm'), ('1.0.1', 'Thread’ler, yeni dil sunucusu'), ('2.0 beta', 'LLVM ile makine kodu')])},
}
EN = {
    'what-is-saqut/': {
        'titles': ('What is saQut?', 'saQut is a compiled language for Linux with structs, classes, generics and green threads.'),
        'top': ('Easy to read, close to the machine.', 'saQut is a statically typed language for Linux. Write a file, type saqut run, and LLVM turns it into machine code.'),
        'tour': [('Give your data names.', 'You write the fields of a struct. A missing field or a wrong type does not compile.'),
                 ('Split it into classes as it grows.', 'There is single inheritance, and there are interfaces and generics.'),
                 ('Empty values hold no surprise.', 'Only an opt value can be empty, and you ask before you use it.'),
                 ('You cannot overlook an error.', 'A function that can fail returns a Result. The caller decides what happens next.'),
                 ('Numbers never change by themselves.', 'You write the conversion with as. No fraction gets lost in silence.')],
        'status': ('Where is it today?', '“Stable” means implemented and covered by tests. The syntax can still change during the beta.'),
        'groups': [('Stable', 'mint', ['Structs', 'Classes', 'Interfaces', 'Enums', 'Generics', 'Lambdas', 'Modules', 'opt and Result', 'Bounds checks', 'Reference counting', 'weak', 'Strings and arrays', 'decimal', 'Math']),
                   ('Beta', 'blue', ['Green threads', 'Channels', 'mutex and atomic', 'VS Code extension', 'Language server', 'Debugger', 'Files', 'Time', 'Processes', 'Map and Set', 'JSON, CSV, XML', 'Regular expressions', 'TCP and HTTP']),
                   ('Experimental', 'ember', ['Standalone executables', 'gdb and lldb information']),
                   ('Next', 'violet', ['Calling C libraries', 'Single-file installation'])],
        'next': 'See the roadmap'},
    'roadmap/': {
        'titles': ('saQut roadmap', 'What saQut can do today, and what comes next.'),
        'top': ('This is here today. The road goes on.', 'What you can use today with saQut 2.0 beta, and what it will gain if you wait a little.'),
        'today': [('Language', ['Machine code through LLVM', 'Classes and interfaces', 'Generics', 'Errors as Result values', 'Reference counting']),
                  ('Threads', ['Green threads', 'Channels', 'Locks and atomics']),
                  ('Library', ['Map and Set', 'TCP and HTTP', 'JSON, XML, CSV', 'INI, dotenv, TOML', 'Regular expressions', 'Calendar and time zones', 'Hashes and encodings', 'Serialization', 'Logging']),
                  ('Tools', ['A single executable: build', 'Which function takes the time: bench --profile', 'What became faster: ir --why'])],
        'road': 'Next',
        'later': 'Later',
        'stops': [('Using C libraries', 'Call libraries installed on your system from saQut code.'),
                  ('The first ready-made libraries', 'zlib for compression, OpenSSL for digests.'),
                  ('SQLite', 'Keep your data in a database inside one file, with no server to run.'),
                  ('HTTPS', 'Encrypted web connections, straight from saQut.'),
                  ('MCP server for AI tools', 'Your assistant finds functions in your project without reading whole files.'),
                  ('Getters and setters', 'A class method that you read and write like a field.'),
                  ('Rename in the editor', 'Change a name once and it changes in every file.')],
        'more': [('Linter', 'Points at code that runs but will cause trouble later.'), ('Formatter', 'Puts your code in one layout with one command.'),
                 ('Package manager', 'Adds saQut libraries written by others to your project.'), ('Union types', 'A variable can be one of several types.'),
                 ('defer', 'Write the cleanup first; it runs however the function ends.'), ('UDP', 'Short, fast messages for games and live streams.'),
                 ('Faster builds', 'The standard library is not compiled again every time.'), ('Optimization summary with charts', 'See at a glance how far each function improved.')],
        'past': ('How we got here', [('0.8.0', 'First public preview'), ('0.9.4', 'try/catch in the experimental JIT'), ('1.0.0', 'First stable release'), ('1.0.1', 'Threads, a new language server'), ('2.0 beta', 'Machine code through LLVM')])},
}


def chips(names):
    return '<ul class="chips">' + ''.join(f'<li>{name}</li>' for name in names) + '</ul>'


def top(words):
    return f'<section class="top"><div class="wrap"><h1>{words[0]}</h1><p class="lead">{words[1]}</p></div></section>'


def what(t, code, end):
    said = ''.join(f'<div style="order:{n}"{" class=on" if n == 0 else ""}><h2>{title}</h2><p class="lead">{text}</p></div>' for n, (title, text) in enumerate(t['tour']))
    shown = ''.join(f'<div style="order:{n}"{" class=on" if n == 0 else ""}><pre class="code">{code((first + chr(10) * 2 + body).strip())}</pre><pre class="out">{output}</pre></div>'
                    for n, (first, body, output) in enumerate(TOUR))
    groups = ''.join(f'<div class="group" style="--c:var(--{colour})"><h3>{name}</h3>{chips(items)}</div>' for name, colour, items in t['groups'])
    return f'''{top(t['top'])}
<section class="tour" data-scene="tour"><div class="stage wrap"><div class="acts">{said}</div><div class="acts">{shown}</div></div></section>
<section class="block wrap"><h2>{t['status'][0]}</h2><p class="lead">{t['status'][1]}</p>{groups}<div class="gos"><a class="go next" href="../roadmap/">{t['next']}</a></div></section>
{end}'''


def roadmap(t, code, end, rainbow):
    today = ''.join(f'<div class="group" style="--c:var(--{colour})"><h3>{name}</h3>{chips(items)}</div>'
                    for (name, items), colour in zip(t['today'], ['pink', 'amber', 'mint', 'blue']))
    bend = ['M50 0C95 30 95 70 50 100', 'M50 0C5 30 5 70 50 100']
    stops = ''.join(f'<li style="--c:{rainbow[n * 9 // 6]}"><svg viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><path class="bed" d="{bend[n % 2]}"/><path class="paint" d="{bend[n % 2]}"/></svg>'
                    f'<div><h3>{title}</h3><p>{text}</p></div></li>' for n, (title, text) in enumerate(t['stops']))
    more = ''.join(f'<div><dt>{name}</dt><dd>{text}</dd></div>' for name, text in t['more'])
    past = ''.join(f'<li><b>{version}</b>{text}</li>' for version, text in t['past'][1])
    return f'''{top(t['top'])}
<section class="block wrap">{today}</section>
<section class="road" data-scene="road"><div class="wrap"><h2>{t['road']}</h2><ol>{stops}</ol></div></section>
<section class="how"><div class="block wrap"><h2>{t['later']}</h2><dl class="more">{more}</dl></div></section>
<section class="block wrap"><h2>{t['past'][0]}</h2><ol class="past">{past}</ol></section>
{end}'''


def check(saqut):
    for first, body, output in TOUR:
        with tempfile.TemporaryDirectory() as folder:
            file = Path(folder) / 'tour.sqt'
            file.write_text(first + '\nint main() {\n' + re.sub('^', '    ', body, flags=re.M) + '\n    return 0;\n}\n')
            run = subprocess.run([saqut, 'run', file], capture_output=True, text=True)
            print('ok' if run.stdout.strip() == output else f'DIFFERENT: {run.stdout!r} {run.stderr}')


if __name__ == '__main__':
    check(sys.argv[1])
