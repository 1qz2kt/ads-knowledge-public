export const meta = {
  name: 'kb-rulings',
  description: 'Rule on flagged conflicts and contradicted claims (one stronger-model agent per ruling pack, rulings written to files)',
  phases: [{ title: 'Rule', detail: 'one Opus agent per pack' }],
}
// args: { brief, model, jobs: [{platform, dir, corpus, n}] }  -> reads dir/rule/rNNN.md, writes dir/rule/out/rNNN.jsonl
const pad = n => String(n).padStart(3, '0')
const items = []
for (const j of args.jobs) for (let i = 1; i <= j.n; i++) items.push({ ...j, pack: `r${pad(i)}` })
const out = await parallel(items.map(it => () =>
  agent(`Follow the brief in ${args.brief} (read it first).
PLATFORM: ${it.platform}
INPUT: ${it.dir}/rule/${it.pack}.md
OUTPUT: ${it.dir}/rule/out/${it.pack}.jsonl
CORPUS: ${it.corpus}`,
    { agentType: 'kb-worker', model: args.model || 'opus', label: `${it.platform} ${it.pack}`, phase: 'Rule' })
    .then(r => ({ platform: it.platform, pack: it.pack, reply: r }))))
return out.filter(Boolean)
