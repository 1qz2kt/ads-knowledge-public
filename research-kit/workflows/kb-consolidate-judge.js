export const meta = {
  name: 'kb-consolidate-judge',
  description: 'Judge consolidation packs: candidate number conflicts and non-official facts against official facts (one Haiku agent per pack, verdicts written to files)',
  phases: [{ title: 'Judge', detail: 'one Haiku agent per pack', model: 'haiku' }],
}
// args: { brief, jobs: [{platform, dir, packs?: ["conflicts/c001", ...], nConflicts?, nTier?, skip?: [...]}] }
const pad = n => String(n).padStart(3, '0')
const items = []
for (const j of args.jobs) {
  let packs = j.packs || []
  if (!j.packs) {
    for (let i = 1; i <= (j.nConflicts || 0); i++) packs.push(`conflicts/c${pad(i)}`)
    for (let i = 1; i <= (j.nTier || 0); i++) packs.push(`tiercheck/t${pad(i)}`)
  }
  for (const p of packs) if (!(j.skip || []).includes(p)) items.push({ platform: j.platform, dir: j.dir, pack: p })
}
const out = await parallel(items.map(it => () =>
  agent(`Follow the brief in ${args.brief} (read it first).
PLATFORM: ${it.platform}
INPUT: ${it.dir}/${it.pack}.md
OUTPUT: ${it.dir}/out/${it.pack.replace('/', '-')}.jsonl`,
    { agentType: 'kb-worker', model: 'haiku', label: `${it.platform} ${it.pack}`, phase: 'Judge' })
    .then(r => ({ platform: it.platform, pack: it.pack, reply: r }))))
return out.filter(Boolean)
