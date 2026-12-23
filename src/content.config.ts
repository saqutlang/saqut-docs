import { defineCollection, z } from 'astro:content';
import { docsLoader } from '@astrojs/starlight/loaders';
import { docsSchema } from '@astrojs/starlight/schema';

export const collections = {
	docs: defineCollection({
		loader: docsLoader(),
		// `upcoming: true` marks a page about something the compiler does not have yet. It adds the
		// notice (src/components/PageTitle.astro) and the menu badge (astro.config.mjs), and
		// scripts/check-examples.py does not run its blocks. Delete the line when the feature ships.
		schema: docsSchema({ extend: z.object({ upcoming: z.boolean().optional() }) }),
	}),
};
