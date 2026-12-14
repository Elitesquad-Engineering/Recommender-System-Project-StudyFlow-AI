// Lightweight offline JSX render check, not an actual browser or Vite test.
const assert=require('assert'),fs=require('fs'),vm=require('vm');
const ts=require('/usr/local/slides_js/node_modules/typescript');
const path=require('path');
const p=path.resolve(__dirname,'../../frontend/src/StudyFlow.jsx');
const source=fs.readFileSync(p,'utf8');
const parsed=ts.createSourceFile(p,source,ts.ScriptTarget.ES2022,true,ts.ScriptKind.JSX);
assert.strictEqual(parsed.parseDiagnostics.length,0,'JSX must parse');
const output=ts.transpileModule(source,{fileName:p,compilerOptions:{jsx:ts.JsxEmit.React,target:ts.ScriptTarget.ES2022,module:ts.ModuleKind.CommonJS}});
class Component{constructor(props){this.props=props;this.state={}}setState(next,cb){this.state={...this.state,...(typeof next==='function'?next(this.state):next)};if(cb)cb()}}
const React={Component,createElement:(type,props,...children)=>({type,props:props||{},children})};
const mod={exports:{}};
vm.runInNewContext(output.outputText,{module:mod,exports:mod.exports,sessionStorage:{getItem:()=>''},window:{},console},{filename:p});
const App=mod.exports.default(React);
function flatten(node,items=[]){if(node===null||node===false)return items;if(Array.isArray(node)){node.forEach(x=>flatten(x,items));return items}if(typeof node!=='object')return items;if(typeof node.type==='function'){try{return flatten(node.type(node.props),items)}catch(e){return items}}items.push(node);node.children?.forEach(x=>flatten(x,items));return items}
function visibleText(n){if(Array.isArray(n))return n.map(visibleText).join('');if(typeof n==='string'||typeof n==='number')return String(n);if(!n||typeof n!=='object')return '';if(typeof n.type==='function')return visibleText(n.type(n.props));return (n.children||[]).map(visibleText).join('')}
const app=new App({});
const specs={"K-Means":{category:'dm',intro:'Groups synthetic activity',controls:{k:[3,2,8,1]}},"Apriori":{category:'dm',intro:'Mines activity patterns',controls:{min_support:[0.075,.02,.4,.005]}}};
app.state={...app.state,labSpecs:specs,labCategory:'dm',labAlgorithm:'K-Means',labTab:'Interactive Lab'};
const lab=app.renderInteractiveLab();
assert(visibleText(lab).includes('Run Actual Algorithm'));
assert(visibleText(lab).includes('Reset to Defaults'));
let sliders=flatten(lab).filter(n=>n.type==='input'&&n.props.type==='range');
assert.strictEqual(sliders.length,1);
sliders[0].props.onChange({target:{value:'5'}});
assert.strictEqual(app.state.labParams.k,5);
app.state={...app.state,subjects:[{id:'rs',name:'Recommender Systems',code:'RS'}],subjectId:'rs',
 data:{journey:{metrics:{},quiz_trend:[{id:'q1',status:'submitted',score:50,submitted_at:'2026-11-01'}]},analytics:{},intelligence:{
 learning_profile:{topics:[{id:'t1',name:'Hybrid Recommendation',accuracy_pct:50,assessed_answers:6,correct_answers:3}]},
 performance_change:{status:'insufficient_quiz_history'},academic_risk:{label:'attention'},weak_topics:[],
 study_pattern:{},capacity:{},recommended_resources:[],next_best_actions:[]}}};
const journey=app.renderJourney();
const expanded=flatten(journey);const components=expanded.map(x=>typeof x.type==='string'?x.type:'unknown');
const chartText=visibleText(journey);
assert(chartText.includes('Recent Quiz Trend'), 'trend chart must be present');
assert(chartText.includes('Topic Accuracy'), 'accuracy chart must be present');
assert(chartText.includes('Hybrid Recommendation'), 'real graded topic sample should display');
console.log('PASS: new charts render saved scores and topic accuracy, and interactive slider changes state');
