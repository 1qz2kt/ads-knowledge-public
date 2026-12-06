export const meta = {
  name: 'kb-meta-ai',
  description: 'Ask Meta AI a list of platform questions in the user Chrome, questions only, one browser agent at a time',
  phases: [{ title: 'Ask', detail: 'one Sonnet browser agent per chunk, run one after another' }],
}
// args: { brief, chunks: [{questions, out}] }
const res = []
for (const [i, c] of args.chunks.entries()) {
  phase('Ask')
  const r = await agent(`Follow the brief in ${args.brief} (read it first).
Questions (JSONL): ${c.questions}
Output file (JSONL, resumable): ${c.out}`,
    { model: 'sonnet', label: `chunk ${i + 1}/${args.chunks.length}`, phase: 'Ask' })
  res.push({ chunk: i + 1, reply: r })
}
return res
