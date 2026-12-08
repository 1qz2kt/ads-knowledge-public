export const meta = {
  name: 'kb-flag-review',
  description: 'Review drafted lines whose numbers no fact holds; one Sonnet reviewer per pack writes verdicts',
  phases: [{ title: 'Review' }],
}
const { brief, jobs } = args
const res = await parallel(jobs.map(j => () => agent(
  `Read the brief ${brief} and follow it. Pack: ${j.pack}. Write your verdicts to: ${j.out}`,
  { agentType: 'kb-worker', label: `${j.platform} ${j.pack.split('/').pop()}`, phase: 'Review', model: 'sonnet' })))
return jobs.map((j, i) => ({ platform: j.platform, pack: j.pack, reply: res[i] }))