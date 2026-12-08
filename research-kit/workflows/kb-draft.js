export const meta = {
  name: 'kb-draft',
  description: 'Draft knowledge-base modules from section packs: one Sonnet writer per pack part, then one frame writer per module',
  phases: [{ title: 'Draft', detail: 'one Sonnet writer per part', model: 'sonnet' }, { title: 'Frame', detail: 'one Sonnet writer per module', model: 'sonnet' }],
}
// args: { brief, frameBrief, date, jobs: [{ platform, packs, out, module, parts }] }
//   or   { brief, frameBrief, date, platform, packs, out, mods: [[module, parts], ...] }
//   reads <packs>/<module>/partK.md, writes <out>/<module>/partK.md and <out>/<module>/frame.md
const jobs = args.jobs || args.mods.map(([module, parts]) => ({ platform: args.platform, packs: args.packs, out: args.out, module, parts }))
const results = await pipeline(jobs,
  j => parallel(Array.from({ length: j.parts }, (_, k) => () =>
    agent(`Follow the brief in ${args.brief} (read it first).
PLATFORM: ${j.platform}
PACK: ${j.packs}/${j.module}/part${k + 1}.md
OUTPUT: ${j.out}/${j.module}/part${k + 1}.md`,
      { agentType: 'kb-worker', model: 'sonnet', label: `${j.platform} ${j.module} part ${k + 1}/${j.parts}`, phase: 'Draft' }))),
  (replies, j) => agent(`Follow the brief in ${args.frameBrief} (read it first).
PLATFORM: ${j.platform}
DATE: ${args.date}
PACK: ${j.packs}/${j.module}/part1.md
PART files: ${Array.from({ length: j.parts }, (_, k) => `${j.out}/${j.module}/part${k + 1}.md`).join(', ')}
OUTPUT: ${j.out}/${j.module}/frame.md`,
    { agentType: 'kb-worker', model: 'sonnet', label: `${j.platform} ${j.module} frame`, phase: 'Frame' })
    .then(r => ({ module: j.module, platform: j.platform, parts: replies, frame: r })))
return results.filter(Boolean)
