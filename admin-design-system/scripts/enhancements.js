/* Form lifecycle and navigation protections shared by every entry point. */
(() => {
const D=window.DS;
const baseInit=D.init;
function validate(input){
 if(!input.matches('input[name]')||['checkbox','radio'].includes(input.type))return;
 const field=input.closest('.field');if(!field)return;
 field.querySelectorAll('[data-error-for]').forEach(e=>e.remove());
 const helper=field.querySelector('.helper[id]');const descriptions=helper?[helper.id]:[];
 if(!input.checkValidity()){
  const label=field.querySelector('label').textContent.replace(' (required)','');
  const error=document.createElement('span');error.className='error-text';error.id=input.id+'-error';error.dataset.errorFor=input.name;
  error.textContent=input.validity.valueMissing?`${label} is required.`:`Enter a valid ${label.toLowerCase()}.`;
  input.after(error);descriptions.push(error.id);input.setAttribute('aria-invalid','true');
 }else input.removeAttribute('aria-invalid');
 if(descriptions.length)input.setAttribute('aria-describedby',descriptions.join(' '));else input.removeAttribute('aria-describedby');
}
D.init=root=>{baseInit(root);root.querySelectorAll('[data-record-form]').forEach(form=>{
 if(form.dataset.lifecycle)return;form.dataset.lifecycle='true';
 form.addEventListener('focusout',e=>validate(e.target));
 form.addEventListener('input',e=>{const field=e.target.closest('.field');const helper=field?.querySelector('.helper[id]');if(helper)e.target.setAttribute('aria-describedby',helper.id);else e.target.removeAttribute('aria-describedby');});
 form.addEventListener('submit',()=>form.querySelectorAll('input').forEach(validate));
});};
const baseDialog=D.dialog;
D.dialog=(title,body,options)=>{const dialog=baseDialog(title,body,options);const dirty=()=>dialog.querySelector('form[data-dirty="true"]');
 dialog.addEventListener('keydown',e=>{
  if(e.key!=='Tab')return;
  const focusables=[...dialog.querySelectorAll('a[href],button,input,select,textarea,summary,[tabindex]')].filter(x=>!x.disabled&&x.tabIndex>=0&&x.getClientRects().length);
  const first=focusables[0],last=focusables[focusables.length-1];
  if(!first){e.preventDefault();dialog.focus();return;}
  if(e.shiftKey&&(document.activeElement===first||!dialog.contains(document.activeElement))){e.preventDefault();last.focus();}
  else if(!e.shiftKey&&(document.activeElement===last||!dialog.contains(document.activeElement))){e.preventDefault();first.focus();}
 });
 dialog.addEventListener('cancel',e=>{if(dirty()&&!window.confirm('Discard unsaved changes and close this dialog?'))e.preventDefault();});
 dialog.addEventListener('click',e=>{if(e.target.closest('[data-close],[data-action="close-dialog"]')&&dirty()&&!window.confirm('Discard unsaved changes and close this dialog?')){e.preventDefault();e.stopImmediatePropagation();}},true);
 return dialog;
};
document.addEventListener('click',e=>{
 const link=e.target.closest('a[href]');if(link?.getAttribute('href')==='#main'){e.preventDefault();e.stopImmediatePropagation();const main=document.getElementById('main');main.tabIndex=-1;main.focus();main.scrollIntoView();return;}if(link&&!link.hasAttribute('download')&&!link.href.startsWith('mailto:')&&!link.hash.startsWith('#main')&&document.querySelector('form[data-dirty="true"]')){
  if(!window.confirm('Leave this page and discard unsaved changes?')){e.preventDefault();e.stopImmediatePropagation();return;}
  document.querySelectorAll('form[data-dirty="true"]').forEach(f=>f.dataset.dirty='false');
 }
 const button=e.target.closest('[data-action]');if(!button)return;
 if(button.dataset.action==='remove-chip'){
  const chip=button.closest('.chip'),container=chip.parentElement;const next=chip.nextElementSibling?.querySelector('button')||chip.previousElementSibling?.querySelector('button');
  if(next)next.focus();else{container.tabIndex=-1;container.focus();}
 }
 if(button.dataset.action==='wizard'){e.preventDefault();e.stopImmediatePropagation();wizard();}
},true);
function wizard(){
 let step=1,title='';const dialog=D.dialog('Create appointment', '<div data-wizard-body></div>');
 const body=dialog.querySelector('[data-wizard-body]');
 const render=()=>{
  body.innerHTML=`<ol class="steps" aria-label="Appointment creation progress">${['Details','Review','Complete'].map((s,i)=>`<li ${step===i+1?'aria-current="step"':''}><span class="step-number">${i+1}</span>${s}</li>`).join('')}</ol>`+
  (step===1?`${D.field('Appointment title (required)','text',title,'Enter a short scheduling label.','required data-wizard-value')}<div class="dialog-actions"><button class="btn" data-wizard-cancel>Cancel</button><button class="btn primary" data-wizard-next>Continue</button></div>`:
   step===2?`<h3>Review before creating</h3><dl><dt>Appointment title</dt><dd>${D.escape(title)}</dd></dl><p class="helper">This creates a local demonstration only.</p><div class="dialog-actions"><button class="btn" data-wizard-back>Back to details</button><button class="btn primary" data-wizard-next>Confirm appointment</button></div>`:
   `<h3 tabindex="-1" data-complete>Sample appointment created</h3><p role="status">${D.escape(title)} is ready in this demonstration. No data was sent to a server.</p><button class="btn primary" data-wizard-cancel>Done</button>`);
  body.querySelector('[data-wizard-cancel]')?.addEventListener('click',()=>dialog.close());
  body.querySelector('[data-wizard-back]')?.addEventListener('click',()=>{step=1;render();});
  body.querySelector('[data-wizard-next]')?.addEventListener('click',()=>{if(step===1){const input=body.querySelector('input');if(!input.reportValidity())return;title=input.value;}step++;render();});
  (body.querySelector('input')||body.querySelector('h3')).focus();
 };
 render();
}
})();
