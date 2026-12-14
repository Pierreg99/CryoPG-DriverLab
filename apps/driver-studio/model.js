"use strict";
const profiles = ["kernel","usb","pcie","gpu","storage","network","wireless","audio","hid","embedded","android","virtual"];
class Simulator {
 constructor(){this.reset();}
 reset(){if(this.state==="active"){this.errors++;return "Stop before reset";}this.state="ready";this.operations=0;this.errors=0;return "Reset";}
 action(a){if(a==="reset")return this.reset();
 if(a==="start"&&this.state==="ready"){this.state="active";return "Started";}
 if(a==="stop"&&this.state==="active"){this.state="ready";return "Stopped";}
 if(a==="fault"&&this.state==="active"){this.state="fault";return "Fault injected";}
 if(a==="io"&&this.state==="active"){const buffer=new Uint8Array(1);buffer[0]=90;if(buffer[0]!==90)throw Error("round trip");this.operations+=2;return "Virtual round trip OK";}
 this.errors++;return "Rejected: "+a+" in "+this.state;}
}
if(typeof module!=="undefined") module.exports={profiles,Simulator};
