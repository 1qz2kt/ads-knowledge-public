export const meta = {
  name: 'kb-helpcentre-reader',
  description: 'Save Meta Help Centre article text from the user\'s Chrome, one read-only browser agent at a time, in chunks',
  phases: [{ title: 'Read', detail: 'one Haiku browser agent per chunk, run one after another', model: 'haiku' }],
}
const results = []
for (let s = args.start; s < args.total; s += args.chunk) {
  const e = Math.min(s + args.chunk, args.total)
  const r = await agent(`Follow the brief in ${args.brief} exactly (read it first).
List file: ${args.list}. Handle the items with array index ${s} to ${e - 1} inclusive (0-based).
Status file: ${args.status}.`,
    { model: 'haiku', label: `items ${s}-${e - 1}`, phase: 'Read' })
  results.push({ range: `${s}-${e - 1}`, reply: r })
  log(`items ${s}-${e - 1}: ${r}`)
}
return results
