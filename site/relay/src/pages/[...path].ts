import type { APIRoute } from 'astro';

// Relay mounted on www.quanti.io/learn by Webflow Cloud.
// The documentation itself is a static site served by our own server;
// this route only fetches the page there and hands it back.
const ORIGIN = 'https://learn-origin.quanti.io';

// The origin serves the site under /learn, whatever path Webflow hands us.
const ORIGIN_BASE = '/learn';

const PASSED_HEADERS = ['content-type', 'etag', 'last-modified', 'location', 'x-robots-tag'];

export const prerender = false;

export const ALL: APIRoute = async ({ request }) => {
	if (request.method !== 'GET' && request.method !== 'HEAD') {
		return new Response('Method not allowed', { status: 405 });
	}

	const url = new URL(request.url);
	let path = url.pathname.startsWith(ORIGIN_BASE) ? url.pathname : ORIGIN_BASE + url.pathname;

	// Webflow strips the trailing slash before the request reaches us, while
	// the origin serves each page as a folder. Without this the two redirect
	// to each other forever (/learn/track <-> /learn/track/).
	const last = path.slice(path.lastIndexOf('/') + 1);
	if (last && !last.includes('.')) path += '/';

	let upstream: Response;
	try {
		upstream = await fetch(ORIGIN + path + url.search, {
			method: request.method,
			headers: { accept: request.headers.get('accept') ?? '*/*' },
			redirect: 'manual',
		});
	} catch {
		return new Response('Documentation temporarily unavailable', { status: 502 });
	}

	const headers = new Headers();
	for (const name of PASSED_HEADERS) {
		const value = upstream.headers.get(name);
		if (value) headers.set(name, value);
	}
	return new Response(upstream.body, { status: upstream.status, headers });
};
