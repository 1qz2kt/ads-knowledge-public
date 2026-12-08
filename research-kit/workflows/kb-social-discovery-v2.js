export const meta = {
  name: 'kb-social-discovery-v2',
  description: 'Find practitioner YouTube videos and public LinkedIn posts or articles per knowledge-base topic (web search limited to those sites; lists candidates only)',
  phases: [{ title: 'Discover', detail: 'one Haiku agent per platform topic group, web search on youtube.com and linkedin.com only', model: 'haiku' }],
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
          source_type: { type: 'string', enum: ['youtube', 'linkedin-post', 'linkedin-article'] },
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
  agent(`You find practitioner videos and posts for a ${g.platform} advertising knowledge base. Read the topic table in ${g.topics_file} and handle ONLY these topic IDs: ${g.ids.join(', ')}.

For each topic run exactly 2 WebSearch calls, mode "standard":
1. allowed_domains ["youtube.com"]: a query for videos from people who run ${g.platform} ads (tests, account walkthroughs, results with numbers, step-by-step setups) on that topic, 2025 or 2026.
2. allowed_domains ["linkedin.com"]: a query for LinkedIn posts or articles by practitioners on that topic, 2025 or 2026.
Keep only results whose URL is a YouTube watch or shorts page (youtube.com/watch?v=..., youtube.com/shorts/...), a LinkedIn post (a linkedin.com post address) or a LinkedIn article (a linkedin.com article address). Drop profile pages (a linkedin.com personal-profile address), company pages, job pages, the platform's own official channel or page, course or webinar sign-up pages, and anything dated before 2025 unless it is a well-known test.
Vietnamese-language results are welcome when they are about running these ads in Vietnam.

Return up to 6 of the best candidates per topic, judged from the search results only (do not open pages). Mark signal "test-or-data" only when the title or snippet shows the source reports its own test, account data or numbers. Put the channel or author name in author_or_outlet.`,
    { model: 'haiku', schema: SCHEMA, label: `${g.platform} ${g.ids.join(',')}`, phase: 'Discover' })
    .then(r => r ? r.candidates.map(c => ({ ...c, platform: g.platform })) : [])))
return out.flat()
