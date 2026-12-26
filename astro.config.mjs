// @ts-check
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';
import sitemap from '@astrojs/sitemap';
import starlightThemeBlack from 'starlight-theme-black';
import { readFileSync } from 'node:fs';

// The TextMate grammar of the VS Code extension (compiler repository, editors/vscode/syntaxes),
// copied here: it colors the ```saqut code blocks.
const saqutGrammar = JSON.parse(readFileSync(new URL('./src/grammars/saqut.tmLanguage.json', import.meta.url), 'utf8'));

// starlight-theme-black without its Geist web fonts: the site keeps the system fonts, and the
// build does not have to download anything.
function themeBlack() {
	const plugin = starlightThemeBlack({
		docs: { showMarkdownActions: false },
		sidebar: { useDropdowns: true },
	});
	const setup = plugin.hooks['config:setup'];
	plugin.hooks['config:setup'] = (options) =>
		setup({
			...options,
			addIntegration: (integration) => {
				const hook = integration.hooks['astro:config:setup'];
				integration.hooks['astro:config:setup'] = (astro) =>
					hook({ ...astro, updateConfig: ({ fonts, ...rest }) => astro.updateConfig(rest) });
				options.addIntegration(integration);
			},
		});
	return plugin;
}

// The signatures of a reference entry (`saqut signature` fences, scripts/reference.py) get a class:
// custom.css hides their copy button, which would cover the text on a phone.
const signatureBlocks = {
	name: 'saqut-signature',
	hooks: {
		postprocessRenderedBlock: ({ codeBlock, renderData }) => {
			if (/(^|\s)signature(\s|$)/.test(codeBlock.meta)) {
				const properties = renderData.blockAst.properties;
				properties.className = [properties.className ?? [], 'signature'].flat();
			}
		},
	},
};

// A sidebar entry. Pages with `upcoming: true` in their frontmatter get the "soon" badge.
function page(slug, label, tr, file = slug) {
	const text = readFileSync(new URL(`./src/content/docs/${file}.md`, import.meta.url), 'utf8');
	const upcoming = /^upcoming: true$/m.test(text.split('---')[1]);
	return {
		slug,
		label,
		translations: { tr },
		...(upcoming && { badge: { text: 'soon', variant: 'caution' } }),
	};
}

// Addresses of the saQut 1 site that search engines know. Each becomes a small page that
// forwards to the new address, so the web server needs no rules.
const redirects = Object.fromEntries(
	Object.entries(JSON.parse(readFileSync(new URL('./src/redirects.json', import.meta.url), 'utf8'))).flatMap(
		([from, to]) => [
			[`/${from}/`, `/${to}/`],
			[`/tr/${from}/`, `/tr/${to}/`],
		],
	),
);

// https://astro.build/config
export default defineConfig({
	site: 'https://saqut.com',
	// the addresses under which the design was tried
	redirects: {
		...redirects,
		...Object.fromEntries(
			['', 'tr/'].flatMap((folder) => [
				[`/newdesign/${folder}`, `/${folder}`],
				[`/newdesign/${folder}speed/`, `/${folder}benchmarks/`],
				[`/newdesign/${folder}what-is-saqut/`, `/${folder}what-is-saqut/`],
				[`/newdesign/${folder}roadmap/`, `/${folder}roadmap/`],
			]),
		),
	},
	integrations: [
		// newdesign/build.py writes these two after the build
		sitemap({ customPages: ['https://saqut.com/benchmarks/', 'https://saqut.com/tr/benchmarks/'] }),
		starlight({
			title: 'saQut',
			logo: {
				src: './public/saqut-logo.png',
				alt: 'saQut',
			},
			favicon: '/favicon.ico',
			head: [
				// PNG favicon fallback for browsers that prefer it
				{
					tag: 'link',
					attrs: { rel: 'icon', type: 'image/png', sizes: '32x32', href: '/favicon-32.png' },
				},
				{
					tag: 'link',
					attrs: { rel: 'icon', type: 'image/png', sizes: '16x16', href: '/favicon-16.png' },
				},
				// Home-screen icon for iOS
				{
					tag: 'link',
					attrs: { rel: 'apple-touch-icon', href: '/favicon-32.png' },
				},
				// Default social share preview image, used by every page unless
				// overridden in that page's own frontmatter `head`.
				{
					tag: 'meta',
					attrs: { property: 'og:image', content: 'https://saqut.com/og-image.png' },
				},
				{
					tag: 'meta',
					attrs: { name: 'twitter:image', content: 'https://saqut.com/og-image.png' },
				},
			],
			plugins: [themeBlack()],
			// The code colors of plain Starlight; the theme only styles the boxes.
			expressiveCode: {
				themes: ['starlight-dark', 'starlight-light'],
				plugins: [signatureBlocks],
				shiki: { langs: [{ ...saqutGrammar, name: 'saqut' }] },
			},
			// Components the theme would replace and the site keeps. The default Head has no web
			// fonts; the default SiteTitle and MobileMenuToggle give a phone menu with collapsible
			// groups and the language and theme choice.
			components: {
				Head: '@astrojs/starlight/components/Head.astro',
				PageTitle: './src/components/PageTitle.astro',
				SiteTitle: '@astrojs/starlight/components/SiteTitle.astro',
				MobileMenuToggle: '@astrojs/starlight/components/MobileMenuToggle.astro',
			},
			customCss: ['./src/styles/custom.css'],
			defaultLocale: 'root',
			locales: {
				root: {
					label: 'English',
					lang: 'en',
				},
				tr: {
					label: 'Türkçe',
					lang: 'tr',
				},
			},
			social: [
				{ icon: 'github', label: 'GitHub', href: 'https://github.com/saqutlang/saqut' },
			],
			sidebar: [
				{
					label: 'Introduction',
					translations: { tr: 'Giriş' },
					collapsed: true,
					items: [
						page('what-is-saqut', 'What is saQut', 'saQut Nedir'),
						page('getting-started', 'Installation', 'Kurulum'),
						page('hello-world', 'First Program', 'İlk Program'),
						page('coming-from', 'Coming from Another Language', 'Başka Dilden Gelenler'),
						page('editor-setup', 'Editor Setup', 'Editör Kurulumu'),
						page('benchmarks/programs', 'Benchmark Programs', 'Ölçüm Programları', 'benchmarks'),
						page('roadmap', 'Roadmap', 'Yol Haritası'),
					],
				},
				{
					label: 'Basics',
					translations: { tr: 'Temeller' },
					collapsed: true,
					items: [
						page('program', 'What Is a Program', 'Program Nedir'),
						page('variables', 'Variables and Constants', 'Değişkenler ve Sabitler'),
						page('data-types', 'Data Types', 'Veri Tipleri'),
						page('numbers', 'Number Types', 'Sayı Tipleri'),
						page('decimal', 'decimal', 'decimal'),
						page('bool', 'bool', 'bool'),
						page('text', 'Text', 'Metin'),
						page('operators', 'Operators', 'Operatörler'),
						page('type-casting', 'Type Conversion', 'Tip Dönüşümü'),
					],
				},
				{
					label: 'Decisions and Loops',
					translations: { tr: 'Karar ve Tekrar' },
					collapsed: true,
					items: [
						page('if-else', 'if and else', 'if ve else'),
						page('conditions', 'Conditions', 'Koşullar'),
						page('switch', 'switch', 'switch'),
						page('while-loop', 'while Loop', 'while Döngüsü'),
						page('for-loop', 'for Loop', 'for Döngüsü'),
						page('for-in', 'for..in', 'for..in'),
						page('break-continue', 'break and continue', 'break ve continue'),
						page('yield', 'yield', 'yield'),
					],
				},
				{
					label: 'Organizing Code',
					translations: { tr: 'Kodu Düzenlemek' },
					collapsed: true,
					items: [
						page('functions', 'Functions', 'Fonksiyonlar'),
						page('arrays', 'Arrays', 'Diziler'),
						page('strings', 'String Operations', 'String İşlemleri'),
						page('structs', 'Structs', 'Struct'),
						page('enums', 'Enums', 'Enum'),
						page('optional', 'opt and Empty Values', 'opt ve Boş Değer'),
						page('errors', 'Errors', 'Hatalar'),
						page('lambdas', 'Lambdas', 'Lambda'),
						page('classes', 'Classes and Interfaces', 'Sınıflar ve Interface'),
						page('generics', 'Generics', 'Generic'),
						page('modules', 'Modules', 'Modüller'),
						page('c-libraries', 'Using C Libraries', 'C Kütüphanesi Kullanma'),
					],
				},
				{
					label: 'Many Jobs at Once',
					translations: { tr: 'Aynı Anda Birden Çok İş' },
					collapsed: true,
					items: [
						page('threads', 'What Is a Thread', 'Thread Nedir'),
						page('spawn', 'spawn', 'spawn'),
						page('channels', 'Channels', 'Kanallar'),
						page('on-message', 'onMessage', 'onMessage'),
						page('sending-values', 'Sending Values', 'Değer Göndermek'),
						page('locks', 'Locks and Atomics', 'Kilitler ve Atomikler'),
						page('thread-mistakes', 'Common Mistakes', 'Sık Yapılan Yanlışlar'),
						page('what-stops-when', 'What Stops When', 'Ne Olunca Ne Durur'),
						page('memory', 'Memory', 'Bellek'),
					],
				},
				{
					label: 'Command Line',
					translations: { tr: 'Komut Satırı' },
					collapsed: true,
					items: [
						page('cli', 'The saqut Command', 'saqut Komutu'),
					],
				},
				{
					label: 'Standard Library',
					translations: { tr: 'Standart Kütüphane' },
					collapsed: true,
					items: [
						page('string-members', 'string', 'string'),
						page('array-members', 'Arrays', 'Diziler'),
						page('map', 'Map and Set', 'Map ve Set'),
						page('thread-members', 'channel, mutex, atomic', 'channel, mutex, atomic'),
						page('math', 'math', 'math'),
						page('random', 'random', 'random'),
						page('thread-module', 'thread', 'thread'),
						page('memory-module', 'memory', 'memory'),
						page('fs', 'fs', 'fs'),
						page('todo-list', 'Tutorial: To-Do List', 'Uygulama: Yapılacaklar'),
						page('path', 'path', 'path'),
						page('buffer', 'buffer', 'buffer'),
						page('standard-streams', 'stdin, stdout, stderr', 'stdin, stdout, stderr'),
						page('encoding', 'encoding, utf8, latin1', 'encoding, utf8, latin1'),
						page('json', 'json', 'json'),
						page('csv', 'csv', 'csv'),
						page('xml', 'xml', 'xml'),
						page('config', 'ini, dotenv, toml', 'ini, dotenv, toml'),
						page('regex', 'regex', 'regex'),
						page('serialize', 'serialize', 'serialize'),
						page('hash', 'hash', 'hash'),
						page('openssl', 'openssl', 'openssl'),
						page('zlib', 'zlib', 'zlib'),
						page('sqlite', 'sqlite', 'sqlite'),
						page('url', 'url', 'url'),
						page('net', 'net', 'net'),
						page('http', 'http', 'http'),
						page('os', 'os', 'os'),
						page('sys', 'sys', 'sys'),
						page('terminal', 'terminal', 'terminal'),
						page('time', 'time', 'time'),
						page('process', 'process', 'process'),
						page('cli-module', 'cli (module)', 'cli (modül)'),
						page('log', 'log', 'log'),
					],
				},
			],
		}),
	],
});
