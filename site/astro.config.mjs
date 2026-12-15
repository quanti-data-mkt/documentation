// @ts-check
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';

// Prototype: the documentation served under www.quanti.io/learn,
// English at the root, French under /learn/fr.
export default defineConfig({
	site: 'https://www.quanti.io',
	base: '/learn',
	integrations: [
		starlight({
			title: 'QUANTI:',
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
				{ slug: 'get-started' },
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
				{ slug: 'ask-ai' },
			],
		}),
	],
});
