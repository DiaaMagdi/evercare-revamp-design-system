/* Run in browser DevTools after serving the package:
   await (await import(new URL('tools/browser-checks.js', location.href))).runChecks()
   No external test dependencies. Returns structured evidence. */
const BASE = new URL('../', import.meta.url);
export async function runChecks() {
  const widths=[320,375,768,1024,1280,1440,1920];
  const urls=['#overview','#foundations','#components','#patterns','#assets','#guidelines',...['dashboard','records','record-details','create-edit','settings','users','states'].map(x=>'examples/admin-page-examples/'+x+'.html')];
  const results=[];const iframe=document.createElement('iframe');iframe.style.cssText='position:fixed;left:-10000px;top:0;height:1000px;border:0;';iframe.title='Automated design system viewport check';document.body.append(iframe);
  const visit=async(url,width,dir='ltr',theme='light',scale=1)=>{iframe.style.width=width+'px';await new Promise((resolve,reject)=>{iframe.onload=resolve;iframe.onerror=reject;const target=new URL(url.startsWith('#')?'index.html'+url:url,BASE);target.searchParams.set('qa',Date.now());iframe.src=target.href;});const doc=iframe.contentDocument;doc.documentElement.dir=dir;doc.documentElement.dataset.theme=theme;doc.documentElement.style.fontSize=16*scale+'px';await new Promise(r=>iframe.contentWindow.requestAnimationFrame(()=>iframe.contentWindow.requestAnimationFrame(r)));const w=doc.documentElement.clientWidth;const overflow=doc.documentElement.scrollWidth>w;const offenders=overflow?[...doc.querySelectorAll('body *')].filter(x=>{const r=x.getBoundingClientRect();return r.width&&r.right>w+1&&getComputedStyle(x).position!=='absolute'&&!x.closest('.table-scroll,pre,.tabs');}).slice(0,8).map(x=>({tag:x.tagName,cls:x.className,text:x.textContent.slice(0,60),right:Math.round(x.getBoundingClientRect().right)})):[];const missingImages=[...doc.images].filter(x=>!x.complete||!x.naturalWidth).map(x=>x.getAttribute('src'));const missingIcons=[...doc.querySelectorAll('use')].map(x=>x.getAttribute('href')).filter(h=>!doc.querySelector(h));const ids=[...doc.querySelectorAll('[id]')].map(x=>x.id);const duplicates=ids.filter((x,i)=>ids.indexOf(x)!==i);const unlabeled=[...doc.querySelectorAll('input,textarea,select')].filter(x=>!x.labels?.length&&!x.getAttribute('aria-label')&&!x.getAttribute('aria-labelledby')).map(x=>x.outerHTML.slice(0,100));results.push({url,width,dir,theme,scale,overflow,offenders,missingImages,missingIcons,duplicates,unlabeled});};
  for(const width of widths)for(const url of urls)await visit(url,width);
  for(const url of urls)await visit(url,375,'rtl','dark');
  for(const url of ['#overview','#components','examples/admin-page-examples/records.html','examples/admin-page-examples/create-edit.html'])await visit(url,1280,'ltr','light',2);
  iframe.remove();const failures=results.filter(x=>x.overflow||x.missingImages.length||x.missingIcons.length||x.duplicates.length||x.unlabeled.length);return {testedAt:new Date().toISOString(),checks:results.length,failures,results};
}

export async function runStandaloneChecks(){
 const registry=await (await fetch(new URL('components/component-registry.json',BASE))).json();
 const frame=document.createElement('iframe');frame.style.cssText='width:320px;height:812px;position:fixed;left:-10000px;border:0';frame.title='Standalone component viewport check';document.body.append(frame);const results=[];
 for(const c of registry){await new Promise(r=>{frame.onload=r;frame.src=new URL(c.implementation+'?standaloneQA='+Date.now(),BASE).href;});const d=frame.contentDocument;const ids=[...d.querySelectorAll('[id]')].map(x=>x.id);results.push({id:c.id,rendered:!!d.querySelector('.panel'),overflow:d.documentElement.scrollWidth>d.documentElement.clientWidth,duplicates:ids.filter((v,i)=>ids.indexOf(v)!==i),missingImages:[...d.images].filter(i=>!i.complete||!i.naturalWidth).map(i=>i.src)});}
 frame.remove();return {checks:results.length,failures:results.filter(x=>!x.rendered||x.overflow||x.duplicates.length||x.missingImages.length),results};
}
