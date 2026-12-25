"use strict";
async function loadJSON(path){const res=await fetch(path);if(!res.ok)throw new Error("HTTP "+res.status+" en "+path);const data=await res.json();if(!Array.isArray(data))throw new Error("Datos no válidos en "+path);return data}
function esc(s){return String(s??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]))}
function showError(el,msg){if(el)el.textContent=msg}
