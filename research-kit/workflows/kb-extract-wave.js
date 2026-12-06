export const meta = {
  name: 'kb-extract-wave',
  description: 'Extract evidence-tagged facts from one wave of knowledge-base batches (one lean Haiku extractor per batch)',
  whenToUse: 'Knowledge-base research waves: args {lane, batchDir, rawDir, ids, platform, extra?}',
  phases: [{ title: 'Extract', detail: 'one kb-extractor per batch file', model: 'haiku' }],
}
const { lane, batchDir, rawDir, ids, platform, extra } = args
log(`${platform}: ${ids.length} batches, lane ${lane}`)
const replies = await parallel(ids.map(id => () =>
  agent(`Lane: ${lane}. INPUT: ${batchDir}/${id}.md OUTPUT: ${rawDir}/${id}.jsonl` + (extra ? `\n\n${extra}` : ''),
    { agentType: 'kb-extractor', model: 'haiku', label: `${platform} ${id}`, phase: 'Extract' })
    .then(r => ({ id, reply: typeof r === 'string' ? r.slice(0, 400) : null }))))
const failed = ids.filter((id, i) => !replies[i] || !replies[i].reply)
if (failed.length) log(`no reply from: ${failed.join(', ')}`)
return { replies: replies.filter(Boolean), failed }
