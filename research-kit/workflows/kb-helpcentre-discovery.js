export const meta = {
  name: 'kb-helpcentre-discovery',
  description: 'Find Meta Business Help Centre and Meta for Business news pages for open questions, full-funnel topics and recent changes (web search on Meta sites only; lists URLs, opens nothing)',
  phases: [{ title: 'Discover', detail: 'Haiku agents, WebSearch limited to facebook.com and about.fb.com', model: 'haiku' }],
}
const SCHEMA = {
  type: 'object',
  properties: {
    candidates: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          key: { type: 'string' }, url: { type: 'string' }, title: { type: 'string' },
          date: { type: 'string' }, why: { type: 'string' },
        },
        required: ['key', 'url', 'title'],
      },
    },
  },
  required: ['candidates'],
}
const F = args.file
const KEEP = `Keep only URLs of these forms: https://www.facebook.com/business/help/<number> (any path or query after it is fine), https://www.facebook.com/business/news/..., https://www.facebook.com/business/ads/..., https://www.facebook.com/business/tools/..., https://www.facebook.com/business/measurement/..., https://about.fb.com/news/... Drop everything else (developers.facebook.com, other sites, facebook.com/help consumer pages unless about ads). Judge from titles and snippets only: do not open pages.`
const jobs = []
for (let i = 0; i < args.nGroups; i++) {
  jobs.push(() => agent(`You find Meta Business Help Centre articles that answer specific questions about Meta ads. Read the JSON file ${F} and handle ONLY the questions in groups[${i}] (each has qid, question, terms).

For each question run 2 WebSearch calls, mode "standard", with allowed_domains ["facebook.com"]: one built from the terms, one from the key words of the question (add "Meta Business Help Center" or "Ads Manager" if it helps). ${KEEP}

Return up to 4 best URLs per question, with key = the qid. Prefer the article that states the exact rule, number or setting asked about.`,
    { model: 'haiku', schema: SCHEMA, label: `questions group ${i + 1}`, phase: 'Discover' }))
}
for (const t of args.topics) {
  jobs.push(() => agent(`You find Meta Business Help Centre articles for a knowledge base about Meta advertising. Read the JSON file ${F}, find the entry in "topics" whose key is ${t}, and cover each sub-topic in its "sub" field.

Run one WebSearch call per sub-topic (about 5 to 8 calls), mode "standard", allowed_domains ["facebook.com"]. ${KEEP}

Return up to 20 URLs in all, key = ${t}. Prefer core how-it-works articles (what it is, requirements, limits, eligibility, settings, metrics definitions) over marketing pages.`,
    { model: 'haiku', schema: SCHEMA, label: `topic ${t}`, phase: 'Discover' }))
}
jobs.push(() => agent(`You find official Meta announcements about advertising changes published from 5 November 2026 to today (December 2026). Run about 6 WebSearch calls, mode "standard", with allowed_domains ["facebook.com", "about.fb.com"]: Meta for Business news on new ad features, Advantage+ updates, measurement and attribution changes, policy or ad standards updates, Meta AI tools for advertisers, Threads and WhatsApp ads, all for November and December 2026. ${KEEP}

Return every URL that looks dated 5 November 2026 or later (put the date in "date" if the snippet shows one), key = NEWS. If nothing is that recent, return the 5 most recent ad-related announcements you saw, with dates.`,
  { model: 'haiku', schema: SCHEMA, label: 'news since 2026-11-05', phase: 'Discover' }))
const out = await parallel(jobs)
return out.filter(Boolean).flatMap(r => r.candidates)
