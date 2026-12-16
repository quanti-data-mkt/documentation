// @ts-check
import { defineConfig } from 'astro/config';
import { readFileSync } from 'node:fs';
import starlight from '@astrojs/starlight';

// Written by scripts/import_use_cases.py: one entry per use case, grouped.
const useCases = JSON.parse(readFileSync(new URL('./src/use-cases-sidebar.json', import.meta.url), 'utf8'));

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
	integrations: [
		starlight({
			title: 'QUANTI:',
			logo: {
				light: './src/assets/quanti-light.svg',
				dark: './src/assets/quanti-dark.svg',
				replacesTitle: true,
			},
			// Prototype: keep it out of search engines. Webflow Cloud gives no
			// control over response headers, so the tag lives in the page.
			head: [{ tag: 'meta', attrs: { name: 'robots', content: 'noindex, nofollow' } }],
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
			},
			sidebar: [
				{
					label: 'Get started',
					translations: { fr: 'Bien démarrer' },
					items: [
						{ slug: 'get-started' },
						{
							label: 'Key Concepts',
							translations: { fr: 'Concepts clés' },
							collapsed: true,
							items: [
								{ slug: 'concepts' },
								{ slug: 'concepts/connected-account' },
								{ slug: 'concepts/data-source' },
								{ slug: 'concepts/project' },
								{ slug: 'concepts/project-roles' },
								{ slug: 'concepts/data-refresh' },
								{ slug: 'concepts/real-time-analytics' },
								{ slug: 'concepts/pre-built-report' },
								{ slug: 'concepts/extra-analytics-capacity' },
								{ slug: 'concepts/semantic-layer' },
								{ slug: 'concepts/mmm' },
							],
						},
					],
				},
				{
					label: 'Track',
					items: [
						{ slug: 'track' },
						{
							label: 'Use cases',
							translations: { fr: "Cas d'usage" },
							items: [{ slug: 'track/use-cases' }, { slug: 'track/use-cases/bid-on-margin-google-ads' }],
						},
					],
				},
				{ slug: 'connect' },
				{ slug: 'store' },
				{ slug: 'activate' },
				{
					label: 'Ask AI',
					items: [
						{ slug: 'ask-ai' },
						{ label: 'Use cases', translations: { fr: "Cas d'usage" }, items: useCases },
					],
				},
			],
		}),
	],
});
