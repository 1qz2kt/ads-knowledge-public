export const meta = {
  name: 'kb-social-discovery',
  description: 'Find recent practitioner and social guides per knowledge-base topic (web search only; lists candidates, reads nothing in depth)',
  phases: [{ title: 'Discover', detail: 'one Haiku agent per platform topic group, web search only', model: 'haiku' }],
}
const SCHEMA = {
  type: 'object',
  properties: {
    candidates: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          topic: { type: 'string' }, url: { type: 'string' }, title: { type: 'string' },
          source_type: { type: 'string', enum: ['blog', 'trade-press', 'newsletter', 'x', 'threads', 'linkedin', 'youtube', 'tiktok', 'facebook', 'forum', 'podcast', 'other'] },
          author_or_outlet: { type: 'string' }, date: { type: 'string' },
          signal: { type: 'string', enum: ['test-or-data', 'how-to', 'opinion'] },
          why: { type: 'string' },
        },
        required: ['topic', 'url', 'title', 'source_type', 'signal'],
      },
    },
  },
  required: ['candidates'],
}
const groups = args.groups
const out = await parallel(groups.map(g => () =>
  agent(`You find recent practitioner and social sources for a ${g.platform} advertising knowledge base. Read the topic table in ${g.topics_file} and handle ONLY these topic IDs: ${g.ids.join(', ')}.

For each topic, run 2 WebSearch queries (mode "standard"). Aim them at practical guides from people who run ads: test results, benchmarks, case studies with numbers, step-by-step how-tos, and explanations of how a feature behaves in practice. Prefer 2025-2026 content.
Good sources: named practitioners' blogs and newsletters, agencies' research posts, trade press (for example Search Engine Land, PPC Land, Search Engine Journal, Social Media Today, Marketing Brew, AdExchanger), X or Threads threads, LinkedIn posts, YouTube or TikTok videos by practitioners, and public Facebook posts or pages. Include Vietnamese-language sources when they are about running these ads in Vietnam.
Exclude: reddit.com (never), the platform's own help or developer pages (already covered), product landing pages, sign-up walls, AI-generated listicles with no named author or data, and anything older than 2024 unless it is a classic test.

Return up to 8 of the best candidates per topic. Do not open the pages; judge from the search results. Mark signal "test-or-data" only when the result shows the source reports its own test, data or numbers.`,
    { model: 'haiku', schema: SCHEMA, label: `${g.platform} ${g.ids.join(',')}`, phase: 'Discover' })
    .then(r => r ? r.candidates.map(c => ({ ...c, platform: g.platform })) : [])))
return out.flat()
