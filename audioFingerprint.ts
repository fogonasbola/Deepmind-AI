import type {AudioFingerprint} from "./types";
export async function analyzeAudioFile(file:File):Promise<AudioFingerprint>{
 const data=await file.arrayBuffer(); const Ctx=window.AudioContext||(window as any).webkitAudioContext; const ctx=new Ctx();
 try{const audio=await ctx.decodeAudioData(data.slice(0)); const ch=[] as Float32Array[]; for(let c=0;c<audio.numberOfChannels;c++)ch.push(audio.getChannelData(c)); const mono=new Float32Array(audio.length);
 for(let i=0;i<audio.length;i++){let s=0;for(const x of ch)s+=x[i];mono[i]=s/ch.length}
 let sq=0,peak=0,cross=0;for(let i=0;i<mono.length;i++){sq+=mono[i]*mono[i];peak=Math.max(peak,Math.abs(mono[i]));if(i&&((mono[i]>=0)!==(mono[i-1]>=0)))cross++}
 const rms=Math.sqrt(sq/Math.max(1,mono.length)); const zeroCrossingRate=cross/Math.max(1,mono.length-1); let stereoCorrelationApprox:number|undefined;
 if(ch.length>=2){let lr=0,ll=0,rr=0;const L=ch[0],R=ch[1],step=Math.max(1,Math.floor(L.length/200000));for(let i=0;i<L.length;i+=step){lr+=L[i]*R[i];ll+=L[i]*L[i];rr+=R[i]*R[i]}stereoCorrelationApprox=lr/Math.sqrt(Math.max(1e-12,ll*rr))}
 const win=Math.max(32,Math.round(audio.sampleRate*.01));let running=0,envPeak=0;const env:number[]=[];for(let i=0;i<mono.length;i++){running+=Math.abs(mono[i]);if(i>=win)running-=Math.abs(mono[i-win]);if(i%win===0){const e=running/Math.min(win,i+1);env.push(e);envPeak=Math.max(envPeak,e)}}let hit=-1;for(let i=0;i<env.length;i++){if(env[i]>=envPeak*.8){hit=i;break}}
 return{durationSec:audio.duration,rms,peak,zeroCrossingRate,stereoCorrelationApprox,attackSecApprox:hit<0?undefined:hit*win/audio.sampleRate};
 }finally{await ctx.close()}
}
