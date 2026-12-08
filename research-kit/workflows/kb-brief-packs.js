export const meta = {
  name: 'kb-brief-packs',
  description: 'Run one agent per pack with a written brief (a Read/Write-only agent type is required; model chosen by the caller); each writes one output file',
  phases: [{ title: 'Packs', detail: 'one agent per pack' }],
}
// args: { brief, agentType, model?, jobs: [{ platform, pack, out }] }
// agentType is required: these agents read untrusted passages, so name a Read/Write-only type (kb-worker, kb-qa or kb-extractor).
const { brief, agentType, model, jobs } = args
if (!['kb-worker', 'kb-qa', 'kb-extractor'].includes(agentType)) throw new Error('kb-brief-packs: args.agentType must be kb-worker, kb-qa or kb-extractor')
const res = await parallel(jobs.map(j => () => agent(
  `Brief: ${brief}\nInput pack: ${j.pack}\nOutput file: ${j.out}`,
  { label: `${j.platform} ${j.pack.split('/').pop()}`, phase: 'Packs', model: model || 'haiku',
    agentType })))
const failed = jobs.filter((j, i) => !res[i]).map(j => j.pack)
if (failed.length) log(`no reply from ${failed.length} packs`)
return { replies: jobs.map((j, i) => ({ platform: j.platform, pack: j.pack.split('/').pop(), reply: res[i] })), failed }
