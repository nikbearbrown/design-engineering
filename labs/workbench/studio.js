(()=>{const stages=JSON.parse(document.getElementById('stage-data').textContent), find=id=>document.getElementById(id);
const names={1:'Paste and handoff',3:'Result hierarchy',4:'Input recovery',5:'Shared status'};
const select=find('week'), form=find('form'), text=find('copy'), variant=find('variant'), result=find('result'), extras=find('extras'), action=find('submit');
const long=stages[0].start.text, short=stages[4].start.input, phrase=stages[0].finish.observed_phrase;
let mode=Number(new URLSearchParams(location.search).get('week')||1);
if(!names[mode])mode=1;
Object.entries(names).forEach(([id,name])=>select.add(new Option(id.padStart(2,'0')+' · '+name,id)));
select.value=String(mode);
function p(t,value,parent=result){const node=document.createElement(t);node.textContent=value;parent.append(node);return node}
function button(label,fn,parent=extras){const b=p('button',label,parent);b.type='button';b.addEventListener('click',fn);return b}
function open(){
 mode=Number(select.value);document.body.dataset.mode=String(mode);
 result.replaceChildren();extras.replaceChildren();form.hidden=mode===5;
 const cap=find('choice');cap.hidden=![1,3].includes(mode);variant.replaceChildren();
 ({1:['Original handoff','Evidence and next action'],3:['Label first','Evidence first']}[mode]||[]).forEach((v,i)=>variant.add(new Option(v,i)));
 if(mode===5){statusComponent();return}
 text.value=mode===4?short:long;
 p('p',stages[mode].show);
 button('Load standard sample',()=>text.value=long);
 if(mode===4)button('Load four-word sample',()=>text.value=short);
}
function statusComponent(){
 const definitions=JSON.parse(JSON.stringify(stages[5].finish));
 const sel=document.createElement('select');sel.setAttribute('aria-label','Choose a status');
 Object.keys(definitions).filter(x=>x!=='surfaces').forEach(x=>sel.add(new Option(x,x)));
 extras.append(sel);
 const edit=document.createElement('input');edit.setAttribute('aria-label','Editable semantic token label');extras.append(edit);
 function display(){
  result.replaceChildren();
  definitions.surfaces.forEach(s=>{
    const section=document.createElement('article');result.append(section);p('h3',s,section);
    const token=definitions[sel.value];p('p',token.symbol+' '+token.label,section).className='status';
  });
 }
 function refresh(){edit.value=definitions[sel.value].label;display()}
 sel.onchange=refresh;edit.oninput=()=>{definitions[sel.value].label=edit.value||'(empty label)';display()};
 button('Toggle monochrome',()=>document.body.classList.toggle('monochrome'));
 refresh();
}
form.onsubmit=ev=>{
 ev.preventDefault();result.replaceChildren();
 const raw=text.value;const words=(raw.match(/[\p{L}\p{N}_]+(?:[’'-][\p{L}\p{N}_]+)*/gu)||[]).length;
 if(raw.length>5000||words<20){
  p('h2',raw.length>5000?'Too long to review':'Too short to review');
  p('p',raw.length>5000?'Shorten to 5,000 characters or less.':'Paste at least 20 words. The current text stays in the box.');
  p('p','Status: not scored · no scorer invoked');button('Return to paste',()=>text.focus(),result);return;
 }
 if(!raw.includes(phrase)){p('h2','Prepared source phrase not found');p('p','This teaching UI only presents evidence for its prepared sample. For a live reading, use Madison separately.');return}
 const observed='“'+phrase+'”', tag='Sage-inspired reading (prepared fixture)';
 if(mode===1&&variant.value==='0'){p('h2','Sage · 0.81 (illustrative)');button('OK',()=>p('p','No specific next action is shown.'),result);return}
 if(mode===3&&variant.value==='0'){p('h2',tag);p('blockquote',observed)}
 else {p('blockquote',observed);p('h2',tag)}
 p('p','The phrase emphasizes comparison against evidence. This is an interpretation, not a calibrated score.');
 button('Review a phrase to revise',()=>{const mark=text.value.indexOf(phrase);text.focus();text.setSelectionRange(mark,mark+phrase.length)},result);
};
select.onchange=open;open();
})();
