(function () {
  'use strict';
  // Publication list: _data/publications.yml in this repository, published by GitHub Pages as data/publications.json.
  // That file is generated from the Google Sheet (see README.md). No code change is needed.
  const FEED = '../data/publications.json';
  // The public rows of the same sheet, read directly (Apps Script "IPC Lab News"). Checked every 30 s, so an edit
  // shows without waiting for the copy in the repository. When it does not answer, the page keeps what it has.
  const SHEET = 'https://script.google.com/macros/s/AKfycbwNoBz6CV-hy7kZjFKRyhjerlrpG4nm5H89jLuc-ZBmju-F5C6c2HOVDi-XXwvABpcv/exec?type=publications&images=deferred';
  const INTERVAL = 30000;
  // Turn {journals:[...], conferences:[...]} from the YAML file into the list this page draws.
  function fromFile(data){
    const list=[];
    [['journals','저널'],['conferences','학회']].forEach(([key,kind])=>{
      (Array.isArray(data&&data[key])?data[key]:[]).forEach(p=>{
        if(!p||typeof p.title!=='string')return;
        const month=Number(p.month)||0,year=Number(p.year)||0;
        const image=typeof p.image==='string'&&/^[\w\-./]+\.(png|jpe?g|gif|webp)$/i.test(p.image)&&!p.image.includes('..')?new URL('../'+p.image.replace(/^\/+/,''),location.href).href:'';
        list.push({kind,year:String(year||''),order:month?year*100+month:0,title:p.title,authors:String(p.authors||''),venue:String(p.venue||''),link:String(p.link||''),badges:Array.isArray(p.badges)?p.badges.map(String):(p.badges?[String(p.badges)]:[]),image});
      });
    });
    return list;
  }
  // Turn the rows of the sheet feed into the same list as fromFile. Pictures already in the repository are reused;
  // a new one is loaded from the sheet until the next copy.
  function fromSheet(rows,file){
    const tidy=v=>String(v??'').replace(/\s+/g,' ').trim(),id=p=>[p.kind,p.year,p.title].join('|');
    const copies=new Map(file.map(p=>[id(p),p.image]));
    return Object.keys(TYPE_LABELS).flatMap(kind=>rows.filter(p=>p&&p.kind===kind&&tidy(p.title)).map(p=>{
      const year=tidy(p.year),order=Number(p.order)||0;
      const item={kind,year,order:Math.floor(order/100)===Number(year)?order:0,title:tidy(p.title),authors:tidy(p.authors),venue:tidy(p.venue),link:tidy(p.link),badges:(Array.isArray(p.badges)?p.badges:[]).map(tidy).filter(Boolean),image:''};
      if(p.image||p.imageRow){
        item.image=copies.get(id(item))||String(p.image||'');
        if(!item.image){item.imageRow=p.imageRow;item.imageKey=p.imageKey;}
      }
      return item;
    }));
  }
  const TYPE_LABELS = {'저널':'Journal','학회':'Conference'};
  function safeLink(value) { try { const u=new URL(value); return ['https:','http:'].includes(u.protocol) ? u.href : ''; } catch { return ''; } }
  function safeImage(value) { return /^data:image\/(png|jpeg|gif|webp);base64,[A-Za-z0-9+/=]+$/.test(value||'') ? value : (safeLink(value).startsWith('https://') ? safeLink(value) : ''); }
  const YEAR_OPTIONS = [['','All years'],...['2026','2025','2024','2023','2022'].map(y=>[y,y]),['archive','2015–2021']];
  // Year buttons follow the data: every year from 2022 that has a paper (so 2027 appears by itself), then the 2015–2021 archive.
  function yearOptions(items){
    const years=[...new Set(items.map(p=>Number(p.year)).filter(y=>y>=2022))].sort((a,b)=>b-a).map(String);
    return years.length?[['','All years'],...years.map(y=>[y,y]),['archive','2015–2021']]:YEAR_OPTIONS;
  }
  function venueGroup(value) {
    if(/ECCE[ -]Asia/i.test(value))return 'ECCE-Asia';
    if(/Applied Power Electronics Conference|\bAPEC\b/i.test(value))return 'APEC';
    if(/Energy Conversion Congress|\bECCE\b/i.test(value))return 'ECCE';
    for(const name of ['COMPEL','OCP','ECTC'])if(value.includes(name))return name;
    if(/Transportation Electrification Conference/i.test(value))return 'ITEC';
    return value;
  }
  function authorKey(value){return value.replace(/\band\s+/gi,'').replace(/[.*†‡\s-]/g,'').toLowerCase();}
  const VERIFIED_ALIASES = ['J. Baek','Jaeil Baek','Jae-Il Baek','Chaeyoung Moon','C. Moon','C. Y. Moon','Doyeon Eom','D. Eom','D. Y. Eom'];
  function isLabAuthor(value, names){return names.has(authorKey(value));}
  function nextImageIndex(images,viewportHeight){
    const visible=images.findIndex(img=>{
      if(!img.isConnected)return false;
      const bounds=img.parentElement.getBoundingClientRect();
      return bounds.bottom>0 && bounds.top<viewportHeight;
    });
    return visible<0?0:visible;
  }
  const newestFirst = (a,b)=>(Number(b.year)||0)-(Number(a.year)||0)||(Number(b.order)||0)-(Number(a.order)||0);
  function numberPublications(items){
    return Object.keys(TYPE_LABELS).flatMap(kind=>{
      const group=items.filter(p=>p.kind===kind).sort(newestFirst);
      const prefix=kind==='저널'?'J':'C';
      return group.map((paper,index)=>({...paper,displayId:prefix+(group.length-index)}));
    });
  }
  function filterItems(items, type, year, query, highlighted, venue='') {
    const search=query.trim().toLowerCase();
    return items.filter(p=>p.kind===type && (!year || (year==='archive' ? +p.year>=2015 && +p.year<=2021 : String(p.year)===year)) && (!venue || venueGroup(p.venue)===venue) && (!highlighted || p.badges.length) && (!search || [p.title,p.authors,p.venue,...p.badges].join(' ').toLowerCase().includes(search)))
      .sort(newestFirst);
  }
  if(typeof module==='object' && module.exports){module.exports={fromFile,fromSheet,safeLink,safeImage,filterItems,numberPublications,venueGroup,authorKey,isLabAuthor,nextImageIndex,YEAR_OPTIONS,yearOptions};return;}
  const $=id=>document.getElementById(id);
  let items=[],type='저널',year='',pending=false,queued=false,live=false,file=[],lastContent='';
  const imageLoader=PublicationImages.createImageLoader(new URL(SHEET).href),imageQueue=[],queuedImages=new WeakSet();
  let activeImages=0;
  function queueImages(){
    document.querySelectorAll('.paper-figure img[data-key]').forEach(img=>{
      if(!queuedImages.has(img)){queuedImages.add(img);imageQueue.push(img);}
    });
    drainImages();
  }
  function drainImages(){
    while(!document.hidden && activeImages<5 && imageQueue.length){
      // Recheck the viewport for each available slot, including after scrolling.
      const img=imageQueue.splice(nextImageIndex(imageQueue,innerHeight),1)[0];
      if(!img.isConnected){queuedImages.delete(img);continue;}
      activeImages++;
      imageLoader.load({row:Number(img.dataset.row),key:img.dataset.key}).then(src=>{
        if(!img.isConnected)return;
        if(img.getAttribute('src')!==src)img.src=src;
        img.hidden=false;img.parentElement.querySelector('.image-status').hidden=true;
      }).catch(()=>{
        if(img.isConnected && !img.getAttribute('src'))img.parentElement.querySelector('.image-status').textContent='Image temporarily unavailable';
      }).finally(()=>{activeImages--;queuedImages.delete(img);drainImages();});
    }
  }
  const labAuthors=new Set(VERIFIED_ALIASES.map(authorKey));
  function element(tag, className, text) {const e=document.createElement(tag); if(className)e.className=className;if(text!==undefined)e.textContent=text;return e;}
  function card(p) {
    const article=element('article','paper-card');
    const src=safeImage(p.image)||(typeof p.image==='string'&&p.image.startsWith(location.origin+'/')?p.image:'');
    const deferred=Number.isInteger(p.imageRow) && p.imageRow>=2 && /^[a-f0-9]{64}$/.test(p.imageKey||'');
    if(src || deferred){
      article.classList.add('has-image');const figure=element('figure','paper-figure'),img=element('img');
      img.alt=p.title;img.loading='lazy';img.decoding='async';
      img.addEventListener('error',()=>{figure.remove();article.classList.remove('has-image');},{once:true});
      if(src)img.src=src;
      else {img.hidden=true;img.dataset.row=p.imageRow;img.dataset.key=p.imageKey;figure.append(element('span','image-status','Loading image…'));}
      figure.append(img);article.append(figure);
    }
    const body=element('div','paper-content');body.append(element('div','paper-label',p.displayId));
    const heading=element('h3'),link=safeLink(p.link);
    if(link){const a=element('a','',p.title);a.href=link;a.target='_blank';a.rel='noopener noreferrer';heading.append(a);}else heading.textContent=p.title;
    body.append(heading);
    const authors=element('p','authors');
    p.authors.split(/(,\s*|;\s*|\s+and\s+)/).forEach(part=>{
      const lead=part.match(/^\s*and\s+/i)?.[0]||'';
      if(lead)authors.append(document.createTextNode(lead));
      const name=part.slice(lead.length);
      authors.append(isLabAuthor(name,labAuthors)?element('strong','',name):document.createTextNode(name));
    });body.append(authors,element('p','venue',p.venue));
    if(p.badges.length){const badges=element('div','badges');p.badges.forEach(b=>badges.append(element('span','badge'+(/highlight/i.test(b)?' highlight':''),b)));body.append(badges);}
    if(link){const actions=element('div','paper-actions'),a=element('a','paper-link','Paper link ↗');a.href=link;a.target='_blank';a.rel='noopener noreferrer';a.setAttribute('aria-label','Open paper: '+p.title);actions.append(a);body.append(actions);}
    article.append(body);return article;
  }
  function renderYears(){
    $('years').replaceChildren();
    yearOptions(items.filter(p=>p.kind===type)).forEach(([value,label])=>{const button=element('button','',label);button.type='button';button.dataset.year=value;button.setAttribute('aria-pressed',String(value===year));$('years').append(button);});
  }
  function renderVenues(){
    $('venue-label').textContent=type==='학회'?'Conference':'Journal';
    const previous=$('venue').value,values=[...new Set(items.filter(p=>p.kind===type).map(p=>venueGroup(p.venue)).filter(Boolean))].sort();
    $('venue').replaceChildren();
    [['',type==='학회'?'All conferences':'All journals'],...values.map(v=>[v,v])].forEach(([value,label])=>{const option=element('option','',label);option.value=value;$('venue').append(option);});
    $('venue').value=values.includes(previous)?previous:'';
  }
  function render(){
    const selected=filterItems(items,type,year,$('search').value,$('highlights').checked,$('venue').value);
    document.querySelectorAll('[data-type]').forEach(button=>{button.setAttribute('aria-pressed',String(button.dataset.type===type));button.querySelector('span').textContent=items.filter(p=>p.kind===button.dataset.type).length;});
    $('result-count').textContent=selected.length+' '+(selected.length===1?'publication':'publications');
    const fragment=document.createDocumentFragment();let current=null,list=null;
    selected.forEach(p=>{const key=String(p.year||'');if(key!==current){current=key;const group=element('section','year-group');group.append(element('h2','',key));list=element('div','cards');group.append(list);fragment.append(group);}list.append(card(p));});
    if(!selected.length)fragment.append(element('p','empty','No publications match these filters.'));
    $('results').replaceChildren(fragment);$('results').setAttribute('aria-busy','false');
    queueImages();
  }
  async function load(url){
    const response=await fetch(url,{cache:'no-cache',signal:AbortSignal.timeout?.(20000)});
    if(!response.ok)throw new Error('Request failed');
    return response.json();
  }
  function show(list,forceImages){
    const signature=JSON.stringify(list);
    if(forceImages)imageLoader.invalidate(list);
    if(signature===lastContent && !forceImages){queueImages();return;}
    items=numberPublications(list);lastContent=signature;renderYears();renderVenues();render();
  }
  // Show the copy in the repository first, then what the sheet says now.
  async function refresh(forceImages=false){
    if(pending){queued=queued||forceImages;return;}
    pending=true;if(forceImages)$('refresh').disabled=true;
    try{
      if(!file.length||forceImages){
        try{file=fromFile(await load(FEED));if(file.length && !live)show(file,false);}catch(error){/* The sheet may still answer. */}
      }
      const data=await load(SHEET),list=data && !data.error && Array.isArray(data.publications)?fromSheet(data.publications,file):[];
      // Same rule as tools/sheet-sync: a list that suddenly lost many papers is a mistake.
      if(!list.length||list.length<file.length*0.7)throw new Error('Feed unavailable');
      show(list,forceImages);live=true;$('connection').textContent='';
    }catch(error){
      // A missed background check needs no message: the list on screen stays and the next check follows.
      if(!lastContent||forceImages)$('connection').textContent='Publications could not be loaded. Please reload the page.';
      if(!lastContent){$('results').setAttribute('aria-busy','false');$('result-count').textContent='Connection unavailable';}
    }finally{
      pending=false;$('refresh').disabled=false;
      if(queued){queued=false;refresh(true);}
    }
  }
  document.querySelector('.types').addEventListener('click',event=>{const b=event.target.closest('[data-type]');if(!b)return;type=b.dataset.type;year='';$('venue').value='';renderYears();renderVenues();render();});
  $('years').addEventListener('click',event=>{const b=event.target.closest('[data-year]');if(!b)return;year=b.dataset.year;renderYears();render();});
  $('search').addEventListener('input',render);$('highlights').addEventListener('change',render);$('venue').addEventListener('change',render);$('refresh').addEventListener('click',()=>refresh(true));
  fetch('../members/researchers/',{cache:'no-cache'}).then(r=>{if(!r.ok)throw new Error();return r.text();}).then(html=>{
    const roster=new DOMParser().parseFromString(html,'text/html');
    roster.querySelectorAll('.member-name').forEach(e=>labAuthors.add(authorKey(e.textContent.trim())));
    if(items.length)render();
  }).catch(()=>{});
  document.addEventListener('visibilitychange',()=>{if(!document.hidden){drainImages();refresh();}});
  setInterval(()=>{if(!document.hidden)refresh();},INTERVAL);
  refresh();
})();
