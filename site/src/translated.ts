// Pages that exist in French: 'track', 'track/use-cases/…', '' for the home page.
// The other addresses under /learn/fr show the English text.
export const french = new Set(
	// A page is either <address>/index.mdx or <address>.mdx.
	Object.keys(import.meta.glob('./content/docs/fr/**/*.mdx')).map((file) =>
		file.replace('./content/docs/fr/', '').replace(/(\/?index)?\.mdx$/, ''),
	),
);
