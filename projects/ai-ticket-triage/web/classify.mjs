import model from "./model.mjs";
export function classify(text) {
  const words = text.toLowerCase().match(/[\p{L}\p{N}_]+/gu)?.filter(x => [...x].length >= 2) ?? [];
  const terms = [...words, ...words.slice(1).map((w,i)=>words[i]+" "+w)];
  const counts = new Map();
  for (const term of terms) {
    if (!Object.hasOwn(model.vocab,term)) continue;
    const i=model.vocab[term];
    counts.set(i,(counts.get(i)??0)+1);
  }
  const values=[...counts].map(([i,n])=>[i,n*model.idf[i]]);
  const length=Math.hypot(...values.map(([,v])=>v))||1;
  const logits=model.weights.map((row,c)=>values.reduce((s,[i,v])=>s+row[i]*v/length,model.bias[c]));
  const max=Math.max(...logits), power=logits.map(x=>Math.exp(x-max));
  const total=power.reduce((s,x)=>s+x,0);
  const scores=power.map(x=>x/total);
  const i=scores.indexOf(Math.max(...scores));
  return {label:model.labels[i],route:scores[i]>=model.threshold?model.labels[i]:"manual_review",scores:Object.fromEntries(model.labels.map((l,j)=>[l,scores[j]]))};
}
