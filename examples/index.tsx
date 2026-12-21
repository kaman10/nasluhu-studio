import React from 'react'
import {AbsoluteFill,Composition,registerRoot,useCurrentFrame,Audio,staticFile} from 'remotion'
import {Words} from '../assets/Words'
const words=['Ловим момент','Выбираем кадр','Задаём ритм','Добавляем звук','НА СЛУХУ'].flatMap((p,i)=>p.split(' ').map((text,k)=>({text,startMs:i*2000+k*750,endMs:i*2000+(k?2000:750),timestampMs:null,confidence:null,pageBreakAfter:k===1})))
function Film(){
const f=useCurrentFrame(),i=Math.floor(f/60),u=f%60,t=f/30,Y='#FFD60A',B='#101013',W='#F6F3EC',c=i%2?B:Y,b=i%2?Y:B
return <AbsoluteFill style={{background:b,color:c,fontFamily:'Montserrat',fontWeight:700,alignItems:'center'}}>
<Audio src={staticFile('music.wav')}/>
<div style={{position:'absolute',top:147,width:880,fontSize:32,letterSpacing:4,display:'flex',justifyContent:'space-between'}}><span>НА СЛУХУ</span><span>0{i+1} / 05</span></div>
<svg width="1080" height="1080" style={{position:'absolute',top:280,transform:'scale('+(1-.45*Math.exp(-u/5)+.05*Math.exp(-(u%15)/4))+')'}}>
<g transform="translate(540 540)" fill={c}>
{Array.from({length:48},(_,j)=>{
let x=j-23.5,h=48+550*Math.exp(-x*x/190)*(.55+.45*Math.sin(j*.44+t*10))
return i===2||i===3?<rect key={j} x={x*18-6} y={-h/2} width="12" height={h} rx="6" transform={i===2?'rotate('+(-20+u*.5)+')':''}/>:<ellipse key={j} rx={i===1?360:390} ry={i===4?135:215} stroke={c} strokeWidth="4" fill="none" transform={'rotate('+(j*3.75+t*32)+') translate(0 '+(i===1?95*Math.cos(t*4+j*.26):0)+')'}/>
})}
<circle r="145" fill={b}/><circle r="114" fill={c}/>
{i===1?<rect x="-48" y="-48" width="96" height="96" fill={b}/>:i===3?<g fill={b}><rect x="-42" y="-48" width="28" height="96"/><rect x="14" y="-48" width="28" height="96"/></g>:<path d="M-32 -54L60 0L-32 54Z" fill={b}/>}
</g></svg>
<div style={{position:'absolute',top:1250,fontSize:i===4?150:114,letterSpacing:-6,transform:'translateY('+80*Math.exp(-u/4)+'px)'}}>{['СЪЁМКА','ОТБОР','МОНТАЖ','САУНД','НА СЛУХУ'][i]}</div>
{i<4?<Words words={words} bottom={.207} color={i%2?B:Y} font="Montserrat"/>:<div style={{position:'absolute',top:1480,fontSize:35,letterSpacing:5,color:W}}>DIGITAL-АГЕНТСТВО</div>}
<div style={{position:'absolute',bottom:190,width:860,height:6,background:c+'44'}}><div style={{width:(f+1)/3+'%',height:6,background:c}}/></div>
</AbsoluteFill>}
registerRoot(()=> <Composition id="Studio" component={Film} durationInFrames={300} fps={30} width={1080} height={1920}/>)
