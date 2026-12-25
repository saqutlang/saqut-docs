---
title: "Roadmap"
description: "What saQut has today, and what comes next."
tableOfContents: false
---

What saQut can do today, and what it will gain if you wait a little.

<div class="roadmap not-content">
<div class="roadmap-grid">
<section class="roadmap-column" aria-labelledby="roadmap-today">
<h2 id="roadmap-today">Today</h2>
<p class="roadmap-note">Available now.</p>
<ol class="roadmap-line">
<li class="roadmap-version roadmap-current">
<h3>2.0 <span class="roadmap-badge">beta</span></h3>
<h4>Language</h4>
<ul class="roadmap-done" aria-label="Language: available">
<li>Machine code through LLVM</li>
<li><a href="/classes/">Classes and interfaces</a></li>
<li><a href="/generics/">Generics</a></li>
<li><a href="/errors/">Errors as <code>Result</code> values</a></li>
<li><a href="/memory/">Memory freed by reference counting</a></li>
</ul>
<h4>Threads</h4>
<ul class="roadmap-done" aria-label="Threads: available">
<li><a href="/threads/">Green threads</a></li>
<li><a href="/channels/">Channels</a></li>
<li><a href="/locks/">Locks and atomics</a></li>
</ul>
<h4>Standard library</h4>
<ul class="roadmap-done" aria-label="Standard library: available">
<li><a href="/map/">Map and Set</a></li>
<li><a href="/net/">TCP</a> and <a href="/http/">HTTP</a></li>
<li><a href="/json/">JSON</a>, <a href="/xml/">XML</a>, <a href="/csv/">CSV</a></li>
<li><a href="/config/">INI, dotenv and TOML files</a></li>
<li><a href="/regex/">Regular expressions</a></li>
<li><a href="/time/">Calendar and time zones</a></li>
<li><a href="/url/">URL</a>, <a href="/hash/">hashes</a>, <a href="/encoding/">encodings</a></li>
<li><a href="/buffer/">Binary data</a>, <a href="/serialize/">serialization</a></li>
<li><a href="/random/">Random numbers</a>, <a href="/cli-module/">command line options</a>, <a href="/log/">logging</a></li>
</ul>
<h4>Tools</h4>
<ul class="roadmap-done" aria-label="Tools: available">
<li><a href="/cli/"><code>build</code>: a single executable file</a></li>
<li><code>--cpu</code>: choose the target processor (with the next release)</li>
<li><a href="/cli/"><code>bench --profile</code>: which functions take the time</a></li>
<li><a href="/cli/"><code>ir --why</code>: what the compiler made faster</a></li>
</ul>
</li>
<li class="roadmap-version">
<h3>1.0.1</h3>
<p>Threads, and a rewritten language server and VS Code extension.</p>
</li>
<li class="roadmap-version">
<h3>1.0.0</h3>
<p>The first stable release.</p>
</li>
<li class="roadmap-version">
<h3>0.9.4</h3>
<p><code>try</code>/<code>catch</code> in the experimental JIT.</p>
</li>
<li class="roadmap-version">
<h3>0.8.0</h3>
<p>The first public preview: compiler, virtual machine, error messages, and early editor and debugger support.</p>
</li>
</ol>
</section>
<section class="roadmap-column" aria-labelledby="roadmap-next">
<h2 id="roadmap-next">Next</h2>
<p class="roadmap-note">Coming to saQut.</p>
<ol class="roadmap-todo" aria-label="Next features">
<li>
<h3>Using C libraries</h3>
<p>Call libraries already installed on your system from saQut code (FFI).</p>
</li>
<li>
<h3>The first libraries</h3>
<p>zlib for compression, OpenSSL (digests first), SDL3 for windows and games, and MySQL.</p>
</li>
<li>
<h3>SQLite</h3>
<p>Keep your data in a database inside one file, with no server to run.</p>
</li>
<li>
<h3>HTTPS</h3>
<p>Encrypted web connections, straight from saQut.</p>
</li>
<li>
<h3>MCP server for AI tools</h3>
<p>An AI assistant can look up functions and types in your project without reading whole files.</p>
</li>
<li>
<h3>Getters and setters</h3>
<p>A class method that you read and write like a field.</p>
</li>
<li>
<h3>Rename in the editor</h3>
<p>Change a name once and every use of it changes, in other files too.</p>
</li>
</ol>
<h2 id="roadmap-later" class="roadmap-later">Later</h2>
<p class="roadmap-note">Coming after that.</p>
<ul class="roadmap-todo" aria-label="Later features">
<li>
<h3>Linter</h3>
<p>Points at code that runs but will cause trouble later.</p>
</li>
<li>
<h3>Formatter</h3>
<p>Puts your code in one consistent layout with one command.</p>
</li>
<li>
<h3>Documentation comments</h3>
<p>Describe a function with <code>/** */</code>; your text and the meaning of each parameter appear in the editor of whoever calls it.</p>
</li>
<li>
<h3>Package manager</h3>
<p>Adds saQut libraries written by others to your project.</p>
</li>
<li>
<h3>Union types</h3>
<p>A variable can be one of several types, and <code>is</code> tells which.</p>
</li>
<li>
<h3><code>defer</code></h3>
<p>Write the cleanup first; it runs however the function ends.</p>
</li>
<li>
<h3>UDP</h3>
<p>Networking for short, fast messages, as in games and live streams.</p>
</li>
<li>
<h3>Faster builds</h3>
<p>The standard library is not compiled again every time.</p>
</li>
<li>
<h3>Optimization summary with charts</h3>
<p>See at a glance how far the compiler improved each function.</p>
</li>
</ul>
</section>
</div>
</div>
