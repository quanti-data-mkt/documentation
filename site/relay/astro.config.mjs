// @ts-check
import { defineConfig } from 'astro/config';

// Webflow Cloud adds the adapter, the server output and the base path
// (the mount path of the environment, /learn) at build time.
// Nothing of that belongs here.
export default defineConfig({
	devToolbar: { enabled: false },
});
