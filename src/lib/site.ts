export const SITE = {
  name: 'Ljubomir Ceranic',
  role: 'MSc Quantum Science & Engineering, EPFL',
  tagline:
    'Quantitative research and modelling: pricing, statistics and machine learning, tested honestly and written up with code.',
  email: 'ljubaceranic@gmail.com',
  emailEpfl: 'ljubomir.ceranic@epfl.ch',
  location: 'Lausanne, Switzerland | Belgrade, Serbia',
  github: 'https://github.com/LjubaCeranic',
  linkedin: 'https://www.linkedin.com/in/ljubomirceranic',
};

/** Prefix an internal path with the configured base (works for user and project Pages sites). */
export function url(path: string): string {
  const base = import.meta.env.BASE_URL.replace(/\/$/, '');
  if (/^(https?:|mailto:)/.test(path)) return path;
  return `${base}/${path.replace(/^\//, '')}`;
}

export const CATEGORY_LABEL: Record<string, string> = {
  quant: 'Quant & pricing',
  ml: 'Machine learning',
  research: 'Quantum research',
};

export const STATUS_LABEL: Record<string, string> = {
  complete: 'Complete',
  'in-progress': 'In progress',
  planned: 'Planned',
};
