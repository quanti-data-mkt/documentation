// @ts-check
import { defineConfig } from 'astro/config';
import { existsSync, readFileSync } from 'node:fs';
import sitemap from '@astrojs/sitemap';
import starlight from '@astrojs/starlight';

// Written by scripts/import_gitbook.py: the tree of SUMMARY.md, plus the use cases.
const sidebar = JSON.parse(readFileSync(new URL('./src/sidebar.json', import.meta.url), 'utf8'));

// A French address whose page is not translated shows the English text: it stays
// out of the sitemap (its <head> names the English page as the original).
const docs = new URL('./src/content/docs/', import.meta.url);
const untranslated = (page) => {
	const path = new URL(page).pathname.replace(/\/$/, '');
	if (path !== '/learn/fr' && !path.startsWith('/learn/fr/')) return false;
	const page_ = path.slice('/learn/fr'.length).replace(/^\//, '');
	// A page is either <address>/index.mdx or <address>.mdx.
	const files = page_ ? [`fr/${page_}/index.mdx`, `fr/${page_}.mdx`] : ['fr/index.mdx'];
	return !files.some((file) => existsSync(new URL(file, docs)));
};

// Prototype: the documentation served under www.quanti.io/learn,
// English at the root, French under /learn/fr.
export default defineConfig({
	site: 'https://www.quanti.io',
	// On Webflow Cloud the mount path of the environment replaces this value
	// at build time (it must be /learn there too: the imported pages carry
	// that prefix in their links and image paths).
	base: '/learn',
	// Webflow redirects every address ending with a slash to the one without:
	// links, canonical and hreflang must be written without it.
	trailingSlash: 'never',
	// Addresses of pages that no longer exist, sent to the page that replaces them.
	redirects: {
		'/connect/connectors/piano-analytics-1': '/learn/connect/connectors/piano-analytics',
		'/fr/connect/connectors/piano-analytics-1': '/learn/fr/connect/connectors/piano-analytics',
	},
	integrations: [
		// Declared here, before Starlight, to choose which pages it lists.
		sitemap({
			filter: (page) => !untranslated(page),
			i18n: { defaultLocale: 'root', locales: { root: 'en', fr: 'fr' } },
		}),
		starlight({
			title: 'QUANTI:',
			// Same icon as the site. The file is copied to public/ by import_gitbook.py.
			favicon: '/favicon.png',
			logo: {
				light: './src/assets/quanti-light.svg',
				dark: './src/assets/quanti-dark.svg',
				replacesTitle: true,
			},
			// Titles, canonical, language versions, preview image, structured data
			// and the noindex of the prototype: see src/routeData.ts.
			routeMiddleware: './src/routeData.ts',
			defaultLocale: 'root',
			locales: {
				root: { label: 'English', lang: 'en' },
				fr: { label: 'Français', lang: 'fr' },
			},
			customCss: [
				'@fontsource-variable/inter',
				'@fontsource/fira-code/400.css',
				'./src/styles/quanti.css',
			],
			components: {
				SocialIcons: './src/components/HeaderCta.astro',
				LanguageSelect: './src/components/LanguageSelect.astro',
				ThemeProvider: './src/components/ThemeProvider.astro',
				ThemeSelect: './src/components/ThemeSelect.astro',
			},
			sidebar,
		}),
	],
});
