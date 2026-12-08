export const meta = {
  name: 'kb-qa-packs',
  description: 'Answer knowledge-base open questions from question packs (one Haiku agent per pack, quotes checked by script later)',
  whenToUse: 'Knowledge-base gap questions: args {brief, packDir, outDir, ids, platform}',
  phases: [{ title: 'Answer', detail: 'one Haiku agent per pack', model: 'haiku' }],
}
const { brief, packDir, outDir, ids, platform } = args
const replies = await parallel(ids.map(id => () =>
  agent(`First read your instructions in ${brief} and follow them exactly. Then: INPUT: ${packDir}/${id}.md OUTPUT: ${outDir}/${id}.jsonl`,
    { agentType: 'kb-qa', model: 'haiku', label: `${platform} QA ${id}`, phase: 'Answer' })
    .then(r => ({ id, reply: typeof r === 'string' ? r.slice(0, 200) : null }))))
return { replies: replies.filter(Boolean) }
