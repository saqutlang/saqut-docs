import { defineCollection, z } from 'astro:content';
import { docsLoader } from '@astrojs/starlight/loaders';
import { docsSchema } from '@astrojs/starlight/schema';

export const collections = {
	docs: defineCollection({
		// The address of a page is the path of its file, as by default, but for the measurements: the
		// speed page of newdesign/ stands at benchmarks/ and they are one level below it.
		loader: docsLoader({
			generateId: ({ entry }) =>
				entry
					.replace(/\.mdx?$/, '')
					.replace(/\/index$/, '')
					.replace(/(^|\/)benchmarks$/, '$1benchmarks/programs'),
		}),
		// `upcoming: true` marks a page about something the compiler does not have yet. It adds the
		// notice (src/components/PageTitle.astro) and the menu badge (astro.config.mjs), and
		// scripts/check-examples.py does not run its blocks. Delete the line when the feature ships.
		schema: docsSchema({ extend: z.object({ upcoming: z.boolean().optional() }) }),
	}),
};
