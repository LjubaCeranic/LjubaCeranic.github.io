import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';

const projects = defineCollection({
  loader: glob({ pattern: '**/*.{md,mdx}', base: './src/content/projects' }),
  schema: z.object({
    title: z.string(),
    summary: z.string(),
    // quant = trading / pricing work, ml = machine learning, research = physics / quantum
    category: z.enum(['quant', 'ml', 'research']),
    status: z.enum(['complete', 'in-progress', 'planned']).default('complete'),
    period: z.string(),
    context: z.string().optional(), // e.g. course code, supervisor
    team: z.string().optional(),
    tags: z.array(z.string()).default([]),
    metrics: z.array(z.object({ label: z.string(), value: z.string() })).default([]),
    report: z.string().optional(), // path under /public
    code: z.string().url().optional(),
    codeNote: z.string().optional(),
    featured: z.boolean().default(false),
    order: z.number().default(100),
    draft: z.boolean().default(false),
  }),
});

export const collections = { projects };
