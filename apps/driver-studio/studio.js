"use strict";
const $=id=>document.getElementById(id);
let sim=new Simulator();
for(const p of profiles){const option=document.createElement("option");option.value=p;option.textContent=p;$("profile").append(option);}
function render(message){$("state").textContent=sim.state;$("count").textContent=sim.operations;$("errors").textContent=sim.errors;$("log").textContent=$("profile").value+": "+message;}
for(const a of ["start","stop","fault","io","reset"])$(a).addEventListener("click",()=>render(sim.action(a)));
$("profile").addEventListener("change",()=>{sim=new Simulator();render("New virtual session");});
render("Ready");
