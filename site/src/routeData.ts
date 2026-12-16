// What search engines and link previews read in the <head> of every page.
// Starlight builds a first version; this file corrects and completes it:
//
//  - a title that says where the page sits ("Google Ads | Reverse connectors | QUANTI: Docs"),
//    so two pages with the same name no longer share a title;
//  - a French page that is not translated yet shows the English text: it names the
//    English page as the original (canonical), stays out of search results, and no
//    page announces it as a French version (hreflang);
//  - a preview image, the language in the form link previews expect, and
//    structured data (breadcrumb, article, site).
//
// LEARN_INDEXABLE=1 at build time opens the site to search engines. Without it
// every page says noindex: the documentation is not ready to be indexed yet.
import { defineRouteMiddleware, type StarlightRouteData } from '@astrojs/starlight/route-data';

const SITE = 'QUANTI: Docs';
const HOME = { en: 'QUANTI: Documentation', fr: 'Documentation QUANTI:' };
const INDEXABLE = process.env.LEARN_INDEXABLE === '1';

// Pages that exist in French: 'track', 'track/use-cases/…', '' for the home page.
const french = new Set(
	// A page is either <address>/index.mdx or <address>.mdx.
	Object.keys(import.meta.glob('./content/docs/fr/**/*.mdx')).map((file) =>
		file.replace('./content/docs/fr/', '').replace(/(\/?index)?\.mdx$/, ''),
	),
);

type Entry = StarlightRouteData['sidebar'][number];
type Crumb = { name: string; href?: string };

// The groups of the sidebar that contain the current page, outermost first.
function trail(entries: Entry[], path: Crumb[] = []): Crumb[] | undefined {
	for (const entry of entries) {
		if (entry.type === 'link') {
			if (entry.isCurrent) return path;
			continue;
		}
		const first = entry.entries[0];
		const crumb = { name: entry.label, href: first?.type === 'link' ? first.href : undefined };
		// The first link of a group is the page of the group itself.
		if (first?.type === 'link' && first.isCurrent) return path;
		const found = trail(entry.entries, [...path, crumb]);
		if (found) return found;
	}
	return undefined;
}

export const onRequest = defineRouteMiddleware((context) => {
	const route = context.locals.starlightRoute;
	const site = context.site;
	if (!site) return;

	const fr = route.lang === 'fr';
	const slug = route.id.replace(/^fr(\/|$)/, '');
	const home = slug === '' || slug === 'index';
	const absolute = (path: string) => new URL(path, site).href.replace(/\/$/, '');
	const english = absolute(`/learn/${home ? '' : slug}`);
	const url = route.isFallback || !fr ? english : absolute(`/learn/fr/${home ? '' : slug}`);
	const translated = french.has(home ? '' : slug);

	const data = route.entry.data;
	const crumbs = home ? [] : (trail(route.sidebar) ?? []);
	const parent = crumbs[crumbs.length - 1]?.name;
	const name = home ? HOME[fr ? 'fr' : 'en'] : data.title;
	// The section is added while the title stays short enough to be shown whole (about 65 characters).
	const located = `${name} | ${parent} | ${SITE}`;
	const title =
		home || !parent || located.length > 65 || name.toLowerCase().includes(parent.toLowerCase())
			? `${name} | ${SITE}`
			: located;
	const image = absolute('/learn/og.png');

	// Tags rebuilt here replace the ones Starlight wrote.
	const rebuilt = (tag: (typeof route.head)[number]) =>
		tag.tag === 'title' ||
		(tag.tag === 'link' && ['canonical', 'alternate'].includes(String(tag.attrs?.rel))) ||
		(tag.tag === 'meta' &&
			['og:title', 'og:url', 'og:locale', 'og:site_name', 'robots'].includes(
				String(tag.attrs?.property ?? tag.attrs?.name),
			));
	const head = route.head.filter((tag) => !rebuilt(tag));

	head.push(
		{ tag: 'title', content: title },
		{ tag: 'link', attrs: { rel: 'canonical', href: url } },
		{ tag: 'meta', attrs: { property: 'og:title', content: name } },
		{ tag: 'meta', attrs: { property: 'og:url', content: url } },
		{ tag: 'meta', attrs: { property: 'og:locale', content: fr && !route.isFallback ? 'fr_FR' : 'en_US' } },
		{ tag: 'meta', attrs: { property: 'og:site_name', content: SITE } },
		{ tag: 'meta', attrs: { property: 'og:image', content: image } },
		{ tag: 'meta', attrs: { name: 'twitter:image', content: image } },
	);
	if (translated && !route.isFallback) {
		head.push({
			tag: 'meta',
			attrs: { property: 'og:locale:alternate', content: fr ? 'en_US' : 'fr_FR' },
		});
	}

	// Language versions: only pages that really exist in both languages announce each other.
	if (!route.isFallback) {
		head.push({ tag: 'link', attrs: { rel: 'alternate', hreflang: 'en', href: english } });
		if (translated) {
			head.push({
				tag: 'link',
				attrs: { rel: 'alternate', hreflang: 'fr', href: absolute(`/learn/fr/${home ? '' : slug}`) },
			});
		}
		head.push({ tag: 'link', attrs: { rel: 'alternate', hreflang: 'x-default', href: english } });
	}

	const robots = !INDEXABLE ? 'noindex, nofollow' : route.isFallback ? 'noindex, follow' : undefined;
	if (robots) head.push({ tag: 'meta', attrs: { name: 'robots', content: robots } });

	// Structured data.
	const publisher = {
		'@type': 'Organization',
		name: 'QUANTI:',
		url: absolute('/'),
		logo: absolute('/learn/og.png'),
	};
	const graph: Record<string, unknown>[] = [];
	if (home) {
		graph.push({
			'@type': 'WebSite',
			name: SITE,
			url,
			inLanguage: fr ? 'fr' : 'en',
			description: data.description,
			publisher,
		});
	} else {
		const prefix = fr ? '/learn/fr' : '/learn';
		const items = [{ name: HOME[fr ? 'fr' : 'en'], href: prefix }, ...crumbs, { name: data.title, href: undefined }];
		graph.push({
			'@type': 'BreadcrumbList',
			itemListElement: items.map((item, index) => ({
				'@type': 'ListItem',
				position: index + 1,
				name: item.name,
				...(index === items.length - 1 ? {} : item.href ? { item: absolute(item.href) } : {}),
			})),
		});
		graph.push({
			'@type': 'TechArticle',
			headline: data.title,
			...(data.description ? { description: data.description } : {}),
			inLanguage: fr && !route.isFallback ? 'fr' : 'en',
			url,
			mainEntityOfPage: url,
			image,
			publisher,
			isPartOf: { '@type': 'WebSite', name: SITE, url: absolute('/learn') },
		});
	}
	head.push({
		tag: 'script',
		attrs: { type: 'application/ld+json' },
		content: JSON.stringify({ '@context': 'https://schema.org', '@graph': graph }),
	});

	route.head = head;
});
