import React from 'react';
import type {Caption} from '@remotion/captions';
import {AbsoluteFill,useCurrentFrame,useVideoConfig,interpolate} from 'remotion';
export const Words=({words,color='#FFD60A',bottom=0.24,font='Arial'}:{words:Caption[],color?:string,bottom?:number,font?:string})=>{
 const frame=useCurrentFrame();
 const {fps,width,height}=useVideoConfig();
 const ms=frame*1000/fps;
 const groups:Caption[][]=[];
 for(const word of words){
  let g=groups[groups.length-1];
  const prev=g?.[g.length-1];
  if(!prev||prev.pageBreakAfter||word.startMs-prev.endMs>400||g.length>=4||g.map(w=>w.text).join(' ').length+word.text.length>23){
   g=[];groups.push(g);
  }
  g.push(word);
 }
 const page=groups.find(g=>ms>=g[0].startMs&&ms<g[g.length-1].endMs);
 if(!page)return null;
 const dy=interpolate(ms-page[0].startMs,[0,140],[height*.012,0],{extrapolateRight:'clamp'});
 return <AbsoluteFill style={{alignItems:'center',justifyContent:'flex-end',paddingBottom:height*bottom}}>
 <div style={{transform:'translateY('+dy+'px)',width:'78%',textAlign:'center',fontFamily:font,fontWeight:800,fontSize:width*.061,lineHeight:1.13,overflowWrap:'anywhere',textShadow:'0 3px 12px #000,0 1px 4px #000'}}>
 {page.map((w,i)=><span key={i} style={{color:ms>=w.startMs&&ms<w.endMs?color:'white'}}>{w.text.trim()} </span>)}
 </div></AbsoluteFill>;
};
