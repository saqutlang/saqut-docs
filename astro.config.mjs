// @ts-check
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';
import sitemap from '@astrojs/sitemap';

// https://astro.build/config
export default defineConfig({
	site: 'https://saqut.com',
	integrations: [
		sitemap(),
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
					items: [
						{ label: 'What is saQut', translations: { tr: 'saQut Nedir' }, slug: 'what-is-saqut' },
						{ label: 'Installation', translations: { tr: 'Kurulum' }, slug: 'getting-started' },
						{ label: 'First Program', translations: { tr: 'İlk Program' }, slug: 'hello-world' },
						{ label: 'Coming in alpha.1', translations: { tr: "alpha.1 ile gelecekler" }, slug: 'coming-in-alpha-1' },
					],
				},
			],
		}),
	],
});
