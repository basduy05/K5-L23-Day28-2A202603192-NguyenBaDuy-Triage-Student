// Test the original UI functions with in-memory file input and downloads.
const fs=require('fs'), assert=require('assert/strict'), path=require('path')
const read=name=>fs.readFileSync(path.resolve(__dirname, '../..', name),'utf8')
const html=read("error_triage.html")
const sample=JSON.parse(read("ket-qua/sample40.json"))
assert.match(sample.group_code, /^[A-Z0-9_-]{2,24}$/)
const raw=read(process.argv[2] ? path.resolve(process.argv[2]) :
  'local/P2/nhom_' + sample.group_code + '/triage_P2.json')
const input=JSON.parse(raw)
const D=JSON.parse(read("student_pack/triage_data.js").split("window.D28 = ")[1].trim().slice(0,-1))
const ALL=Object.values(D.seqs).flatMap(q=>q.episodes)
const code=html.slice(html.indexOf("function fnv1a("),html.indexOf("let CODE ="))+
html.slice(html.indexOf("const CAUSES ="),html.indexOf("const OPS ="))+
html.slice(html.indexOf("function hasDigit("),html.indexOf("// ----",html.indexOf("function hasDigit(")))+
html.slice(html.indexOf("function exportTriage("),html.indexOf("// ----",html.indexOf("function importTriage(")))+
'return {sampleEps,importTriage,exportTriage,exportSample}'
const CODE=sample.group_code,ST={triage:{}},SIDX=new Map(),output={},messages=[]
const noop=()=>{},download=(n,s)=>output[n]=JSON.parse(s)
let SAMPLE=[]
const context={ALL,D,CODE,ST,SAMPLE,SIDX,save:noop,renderSampleList:noop,CUR:null,alert:s=>messages.push(s),confirm:()=>true,download}
const ui=new Function(...Object.keys(context),code)(...Object.values(context))
SAMPLE.push(...ui.sampleEps(CODE))
SAMPLE.forEach((e,i)=>SIDX.set(e.ep,i))
ui.exportSample()
assert.deepEqual(output["sample40.json"],sample)
ui.importTriage({target:{files:[{text:async()=>raw}]}})
setImmediate(()=>{
 ui.exportTriage()
 assert.deepEqual(output["triage.json"],input)
 assert.deepEqual(input.map(t=>t.ep),sample.sample.slice(10,20))
 assert.equal(input.length,10)
 assert.ok(input.every(t=>/\d/.test(t.evidence)))
 console.log(CODE,'UI sample export + triage import/export OK',messages)
})
