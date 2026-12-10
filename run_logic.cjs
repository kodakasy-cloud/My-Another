// Harness DOM mínimo: executa JS real do arquivo HTML, NÃO renderiza nem mede frames.
const fs=require('fs'),vm=require('vm'),assert=require('assert/strict'),{performance}=require('perf_hooks');
const nodes=new Map(), timers=[],events={}, frames=[], tests=[];
function node(id){if(!nodes.has(id))nodes.set(id,{id,value:'',hidden:true,checked:false,textContent:'',style:{setProperty(k,v){this[k]=v}},dataset:{},querySelector(){return node('private-p')}});return nodes.get(id)}
node('theme').value='auto';node('accent').value='#475569';node('state').textContent='Sem cofre';
const mq={matches:false};let now=0;
const ctx={document:{getElementById:node,body:node('body'),addEventListener(k,f){events[k]=f}},window:{addEventListener(k,f){events[k]=f}},matchMedia:()=>mq,performance:{now:()=>now},setTimeout:(fn,ms)=>timers.push({fn,ms}),setInterval:(fn)=>{events.tick=fn},requestAnimationFrame:fn=>frames.push(fn),console};
vm.createContext(ctx);vm.runInContext(fs.readFileSync('prototype.html','utf8').split('<script>')[1].split('</script>')[0],ctx);
function check(name,fn){try{fn();tests.push({name,pass:true})}catch(e){tests.push({name,pass:false,error:e.message})}}
function click(id){node(id).onclick()}
function flush(){while(timers.length)timers.shift().fn()}
check('auto claro',()=>assert.equal(node('body').dataset.theme,'light'));
check('auto escuro',()=>{mq.matches=true;mq.onchange();assert.equal(node('body').dataset.theme,'dark')});
check('manual claro',()=>{node('theme').value='light';node('theme').onchange();assert.equal(node('body').dataset.theme,'light')});
check('destaque invalido preservado',()=>{node('accent').value='#ffffff';node('accent').onchange();assert.equal(node('body').style['--accent'],'#475569')});
check('destaque valido',()=>{node('accent').value='#234567';node('accent').onchange();assert.equal(node('body').style['--accent'],'#234567')});
check('3 erros encerram',()=>{click('start');for(let i=0;i<3;i++){node('reentry').value='wrong';node('reentry').oninput();click('confirm')}assert.equal(node('ceremony').hidden,true)});
check('guarda obrigatoria',()=>{click('start');node('reentry').value='FICTICIO-NAO-E-CHAVE-005C';node('reentry').oninput();click('confirm');assert.equal(node('ceremony').hidden,false);node('guard').checked=true;click('confirm');assert.equal(node('ceremony').hidden,true)});
check('expiracao inatividade',()=>{click('start');now+=300001;events.tick();assert.equal(node('ceremony').hidden,true)});
check('expiracao absoluta',()=>{click('start');now+=299999;node('reentry').oninput();now+=299999;node('reentry').oninput();now+=3;events.tick();assert.equal(node('ceremony').hidden,true)});
check('blur externo sintetico',()=>{click('start');events.blur();assert.equal(node('ceremony').hidden,true)});
check('revogacao oculta e bloqueando ate ack',()=>{click('enter');click('slow');click('lock');assert.equal(node('private').hidden,true);assert.equal(node('private-p').textContent,'');assert.match(node('state').textContent,/Bloqueando/);click('enter');assert.equal(node('private').hidden,true);flush();assert.match(node('status').textContent,/atrasado/);assert.match(node('state').textContent,/Bloqueado/)});
check('cancelamento e terminal distintos',()=>{click('enter');click('slow');click('cancel');assert.match(node('status').textContent,/solicitado/);flush();assert.match(node('status').textContent,/Cancelado/)});
check('atalho Ctrl+L',()=>{events.keydown({ctrlKey:true,key:'l',preventDefault(){}});assert.equal(node('private').hidden,true);flush()});
const times=[];for(let i=0;i<10000;i++){click('enter');let t=performance.now();click('lock');times.push(performance.now()-t);flush();frames.length=0}
times.sort((a,b)=>a-b);
const contrast={};for(const [n,a,b] of [['claro_texto','1E293B','F8FAFC'],['escuro_texto','E2E8F0','10141C'],['claro_foco','475569','EEF1F5'],['escuro_foco','79A8ED','171D28']])contrast[n]=ctx.window.lab.ratio(a,b);
const report={node:process.version,tests,contrast,latency_mock_dom_ms:{n:times.length,median:times[4999],p95:times[9499],max:times.at(-1)},warning:'Tempo de handler em DOM falso; não frame, não GPU, não Iced.'};
fs.writeFileSync('evidence/logic.json',JSON.stringify(report,null,2));console.log(JSON.stringify(report,null,2));if(tests.some(t=>!t.pass))process.exitCode=1;
