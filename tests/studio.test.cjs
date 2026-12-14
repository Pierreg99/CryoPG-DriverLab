const assert=require("node:assert/strict");
const {profiles,Simulator}=require("../apps/driver-studio/model.js");
assert.equal(new Set(profiles).size,12);
for(const p of profiles){const d=new Simulator();assert.match(d.action("io"),/Rejected/);d.action("start");d.action("io");assert.equal(d.operations,2,p);d.action("fault");assert.match(d.action("io"),/Rejected/);d.action("reset");assert.equal(d.operations,0);assert.equal(d.state,"ready");}
console.log("Studio model: 12 profile sessions passed");
