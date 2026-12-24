import { getCollection, type CollectionEntry } from 'astro:content';

export async function getProjects(): Promise<CollectionEntry<'projects'>[]> {
  const all = await getCollection('projects', ({ data }) => !data.draft);
  return all.sort((a, b) => a.data.order - b.data.order);
}

/** The research log of a project, if it has one, and how many dated entries it holds. */
export async function getLog(projectId: string) {
  const logs = await getCollection('logs');
  const log = logs.find((l) => l.data.project === projectId);
  if (!log) return undefined;
  const entries = (log.body ?? '').split('\n').filter((l) => l.startsWith('### ')).length;
  return { log, entries };
}
