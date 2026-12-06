export const meta = {
  name: 'kb-brief-packs',
  description: 'Run one agent per pack with a written brief (agent type and model chosen by the caller); each writes one output file',
  phases: [{ title: 'Packs', detail: 'one agent per pack' }],
}
// args: { brief, agentType?, model?, jobs: [{ platform, pack, out }] }
const { brief, agentType, model, jobs } = args
const res = await parallel(jobs.map(j => () => agent(
  `Brief: ${brief}\nInput pack: ${j.pack}\nOutput file: ${j.out}`,
  { label: `${j.platform} ${j.pack.split('/').pop()}`, phase: 'Packs', model: model || 'haiku',
    ...(agentType ? { agentType } : {}) })))
const failed = jobs.filter((j, i) => !res[i]).map(j => j.pack)
if (failed.length) log(`no reply from ${failed.length} packs`)
return { replies: jobs.map((j, i) => ({ platform: j.platform, pack: j.pack.split('/').pop(), reply: res[i] })), failed }
