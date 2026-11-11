/* Standalone component entry point; shared contracts and behaviors stay reusable. */
(() => {
 const D=window.DS,c=window.DS_COMPONENTS.find(c=>c.id===document.body.dataset.component);
 const root=document.getElementById('component-root'),demo=D.demo(c.id);
 root.innerHTML=`<div class="page-heading"><div><p class="eyebrow">${c.category} · reusable specimen</p><h1>${c.title}</h1><p>${c.purpose}</p></div></div><div class="panel">${demo}</div><div class="panel" style="margin-top:var(--space-6)"><h2>Implementation contract</h2><dl>${['anatomy','variants','states','tokens','dimensions','responsive','keyboard','do','dont'].map(k=>`<dt>${k}</dt><dd>${D.escape(c[k])}</dd>`).join('')}</dl><h3>Rendered HTML</h3><pre><code>${D.escape(demo)}</code></pre><p>Include tokens, system CSS, icons.js, core.js, demos.js and enhancements.js. Initialize inserted markup with <code>DS.init(root)</code>.</p></div>`;
 D.init(root);
 function command(){
  const dialog=D.dialog('Find a component','<div class="field"><label for="standalone-command-query">Search components</label><input id="standalone-command-query" type="search" class="input"></div><div class="command-results"></div>');
  const input=dialog.querySelector('input'),results=dialog.querySelector('.command-results');
  const update=()=>{const matches=window.DS_COMPONENTS.filter(c=>c.title.toLowerCase().includes(input.value.toLowerCase()));results.innerHTML=matches.length?matches.map(c=>`<a href="${D.base+c.implementation}">${c.title}<span class="muted small">${c.category}</span></a>`).join(''):'<p>No matching components.</p>';};
  input.oninput=update;update();input.focus();
 }
 document.addEventListener('click',e=>{if(e.target.closest('[data-action="command"]'))command();});
 document.addEventListener('keydown',e=>{if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==='k'&&!document.querySelector('dialog')){e.preventDefault();command();}});
})();
