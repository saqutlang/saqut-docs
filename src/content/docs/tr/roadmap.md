---
title: "Yol Haritası"
description: "saQut'ta bugün neler var, sırada ne var."
tableOfContents: false
---

saQut'un bugün yapabildikleri ve biraz beklersen eklenecekler.

<div class="roadmap not-content">
<div class="roadmap-grid">
<section class="roadmap-column" aria-labelledby="roadmap-today">
<h2 id="roadmap-today">Bugün</h2>
<p class="roadmap-note">Şu an kullanılabilir.</p>
<ol class="roadmap-line">
<li class="roadmap-version roadmap-current">
<h3>2.0 <span class="roadmap-badge">beta</span></h3>
<h4>Dil</h4>
<ul class="roadmap-done" aria-label="Dil: hazır">
<li>LLVM ile makine kodu</li>
<li><a href="/tr/classes/">Class'lar ve interface'ler</a></li>
<li><a href="/tr/generics/">Generic'ler</a></li>
<li><a href="/tr/errors/">Hatalar <code>Result</code> değeri olarak</a></li>
<li><a href="/tr/memory/">Referans sayarak bellek yönetimi</a></li>
</ul>
<h4>Thread'ler</h4>
<ul class="roadmap-done" aria-label="Thread'ler: hazır">
<li><a href="/tr/threads/">Green thread'ler</a></li>
<li><a href="/tr/channels/">Kanallar</a></li>
<li><a href="/tr/locks/">Kilitler ve atomikler</a></li>
</ul>
<h4>Standart kütüphane</h4>
<ul class="roadmap-done" aria-label="Standart kütüphane: hazır">
<li><a href="/tr/map/">Map ve Set</a></li>
<li><a href="/tr/net/">TCP</a> ve <a href="/tr/http/">HTTP</a></li>
<li><a href="/tr/json/">JSON</a>, <a href="/tr/xml/">XML</a>, <a href="/tr/csv/">CSV</a></li>
<li><a href="/tr/config/">INI, dotenv ve TOML dosyaları</a></li>
<li><a href="/tr/regex/">Düzenli ifadeler (regex)</a></li>
<li><a href="/tr/time/">Takvim ve saat dilimleri</a></li>
<li><a href="/tr/url/">URL</a>, <a href="/tr/hash/">özetler</a>, <a href="/tr/encoding/">kodlamalar</a></li>
<li><a href="/tr/buffer/">İkili veri</a>, <a href="/tr/serialize/">serileştirme</a></li>
<li><a href="/tr/random/">Rastgele sayılar</a>, <a href="/tr/cli-module/">komut satırı seçenekleri</a>, <a href="/tr/log/">günlük</a></li>
</ul>
<h4>Araçlar</h4>
<ul class="roadmap-done" aria-label="Araçlar: hazır">
<li><a href="/tr/cli/"><code>build</code>: tek dosyalık çalıştırılabilir program</a></li>
<li><code>--cpu</code>: hedef işlemciyi seçme (sonraki sürümle)</li>
<li><a href="/tr/cli/"><code>bench --profile</code>: süreyi hangi fonksiyonlar alıyor</a></li>
<li><a href="/tr/cli/"><code>ir --why</code>: derleyici neyi hızlandırdı</a></li>
</ul>
</li>
<li class="roadmap-version">
<h3>1.0.1</h3>
<p>Thread'ler; baştan yazılan dil sunucusu ve VS Code eklentisi.</p>
</li>
<li class="roadmap-version">
<h3>1.0.0</h3>
<p>İlk kararlı sürüm.</p>
</li>
<li class="roadmap-version">
<h3>0.9.4</h3>
<p>Deneysel JIT'te <code>try</code>/<code>catch</code>.</p>
</li>
<li class="roadmap-version">
<h3>0.8.0</h3>
<p>İlk açık önizleme: derleyici, sanal makine, hata iletileri, ilk editör ve hata ayıklayıcı desteği.</p>
</li>
</ol>
</section>
<section class="roadmap-column" aria-labelledby="roadmap-next">
<h2 id="roadmap-next">Sırada</h2>
<p class="roadmap-note">saQut'a eklenecekler.</p>
<ol class="roadmap-todo" aria-label="Sıradaki özellikler">
<li>
<h3>C kütüphanelerini kullanma</h3>
<p>Sisteminde kurulu kütüphaneleri saQut kodundan çağırırsın (FFI).</p>
</li>
<li>
<h3>İlk kütüphaneler</h3>
<p>Sıkıştırma için zlib, OpenSSL (önce özetler), pencere ve oyun için SDL3, bir de MySQL.</p>
</li>
<li>
<h3>SQLite</h3>
<p>Verini tek dosyalık bir veritabanında, sunucu çalıştırmadan saklarsın.</p>
</li>
<li>
<h3>HTTPS</h3>
<p>Şifreli web bağlantıları, doğrudan saQut'un içinden.</p>
</li>
<li>
<h3>Yapay zekâ araçları için MCP sunucusu</h3>
<p>Yapay zekâ yardımcısı, projendeki fonksiyon ve tipleri dosyaları baştan sona okumadan bulur.</p>
</li>
<li>
<h3>Getter ve setter</h3>
<p>Class'ta bir metodu alan gibi okuyup yazarsın.</p>
</li>
<li>
<h3>Editörde yeniden adlandırma</h3>
<p>Bir adı bir kez değiştirirsin, öteki dosyalardakiler dahil her kullanımı değişir.</p>
</li>
</ol>
<h2 id="roadmap-later" class="roadmap-later">Daha sonra</h2>
<p class="roadmap-note">Ardından gelecekler.</p>
<ul class="roadmap-todo" aria-label="Daha sonra gelecekler">
<li>
<h3>Linter</h3>
<p>Çalışan ama sonradan başını ağrıtacak kodu gösterir.</p>
</li>
<li>
<h3>Formatter</h3>
<p>Kodu tek komutla aynı düzene sokar.</p>
</li>
<li>
<h3>Belge yorumları</h3>
<p>Fonksiyonunu <code>/** */</code> ile anlatırsın; açıklaman ve her parametrenin anlamı, onu kullanan kişinin editöründe çıkar.</p>
</li>
<li>
<h3>Paket yöneticisi</h3>
<p>Başkalarının yazdığı saQut kütüphanelerini projene eklersin.</p>
</li>
<li>
<h3>Birleşik tipler</h3>
<p>Bir değişken birkaç tipten biri olabilir, hangisi olduğunu <code>is</code> ile sorarsın.</p>
</li>
<li>
<h3><code>defer</code></h3>
<p>Fonksiyon nasıl biterse bitsin, sonunda çalışacak işi baştan yazarsın.</p>
</li>
<li>
<h3>UDP</h3>
<p>Oyun ve canlı yayın gibi hızlı, kısa iletiler için ağ bağlantısı.</p>
</li>
<li>
<h3>Daha hızlı derleme</h3>
<p>Standart kütüphane her seferinde yeniden derlenmez.</p>
</li>
<li>
<h3>Grafikli iyileştirme özeti</h3>
<p>Derleyicinin hangi fonksiyonu ne kadar iyileştirdiğini tek bakışta görürsün.</p>
</li>
</ul>
</section>
</div>
</div>
