'use strict';
const gallery=document.querySelector('#portfolio');
if(gallery){
 const items=[...gallery.querySelectorAll('[data-kind]')],filters=[...document.querySelectorAll('[data-filter]')],status=document.querySelector('#gallery-status');
 function show(kind){let count=0;for(const item of items){item.hidden=kind!=='All'&&item.dataset.kind!==kind;if(!item.hidden)count++;}status.textContent=count+' original '+(count===1?'post':'posts');}
 for(const b of filters)b.addEventListener('click',()=>{filters.forEach(x=>x.setAttribute('aria-pressed',String(x===b)));show(b.dataset.filter);});show('All');
}
const form=document.querySelector('#brief');
if(form){
 const now=new Date(), date=form.elements.date, out=document.querySelector('#draft-text'), draft=document.querySelector('#draft'), link=document.querySelector('#whatsapp'), status=document.querySelector('#copy-status');
 date.min=[now.getFullYear(), String(now.getMonth()+1).padStart(2,'0'),String(now.getDate()).padStart(2,'0')].join('-');
 const opts={wedding:'Wedding or engagement',birthday:'Birthday or celebration',confections:'Miniatures or confections'};
 const selected=new URLSearchParams(location.search).get('occasion');
 if(Object.hasOwn(opts,selected))form.elements.occasion.value=opts[selected];
 form.addEventListener('submit',ev=>{
   ev.preventDefault();
   if(!form.reportValidity())return;
   const f=new FormData(form), notes=String(f.get('notes')||'').trim();
   const name=String(f.get('name')||'').trim();
   const day=new Intl.DateTimeFormat('en-LK',{dateStyle:'long'}).format(new Date(f.get('date')+'T12:00:00'));
   out.value=['Hi Caked by Amna! Could I please get a quote and check availability?', '', ...(name?['Name: '+name]:[]),'Occasion: '+f.get('occasion'),'Event date: '+day,'Servings or pieces: '+f.get('servings'),'Collection: '+f.get('collection'),...(notes?['Notes: '+notes]:[]),'','Thank you!'].join('\n');
   link.href='https://wa.me/94777809923?text='+encodeURIComponent(out.value);
   draft.hidden=false;status.textContent='';out.focus();
 });
 form.addEventListener('input',()=>{if(!draft.hidden){draft.hidden=true;link.removeAttribute('href');}});
 document.querySelector('#copy').addEventListener('click',async()=>{try{await navigator.clipboard.writeText(out.value);status.textContent='Message copied.';}catch{out.focus();out.select();status.textContent='Message selected. Use your device’s Copy command.';}});
}
