const { chromium } = require('playwright'); const fs=require('fs'); const path=require('path');
const B=require('path').resolve(__dirname,'..');
(async()=>{
 const b=await chromium.launch(); const p=await b.newPage();
 // PNG exports
 fs.mkdirSync(B+'/png',{recursive:true});
 const exp=async(svg,w,h,name)=>{const s=fs.readFileSync(B+'/'+svg,'utf8').replace('<svg ',`<svg width="${w}" height="${h}" `);
   await p.setViewportSize({width:w,height:h}); await p.setContent(`<body style="margin:0;background:transparent">${s}</body>`);
   await p.screenshot({path:B+'/png/'+name,omitBackground:true,clip:{x:0,y:0,width:w,height:h}});};
 for (const t of ['light','dark']){
   await exp(`logo/madeprecise-lockup-${t}.svg`,2220,420,`madeprecise-lockup-${t}@3x.png`);
   await exp(`logo/madeprecise-mark-${t}.svg`,1024,1024,`madeprecise-mark-${t}-1024.png`);
   await exp(`icon/madeprecise-icon-${t}.svg`,512,512,`madeprecise-icon-${t}-512.png`);
 }
 await exp('icon/madeprecise-icon-dark.svg',1080,1080,'madeprecise-avatar-1080.png');
 for (const s of [16,32,48,180,192,512]) await exp('icon/favicon.svg',s,s,`favicon-${s}.png`);
 await b.close();
})();
