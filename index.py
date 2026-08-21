from fastapi import FastAPI,HTTPException
from pydantic import BaseModel
from typing import Any
from pathlib import Path
import os,json,re,unicodedata,httpx
app=FastAPI(title="DeepMind AI API",version="0.1.0")
ROOT=Path(__file__).resolve().parent.parent
SCHEMA={"type": "object", "additionalProperties": false, "required": ["identity", "target", "request_type", "research_summary", "historical_facts", "tutorial_recipes", "community_consensus", "conflicts", "synthesis_blueprint", "production_blueprint", "deepmind_plan", "limitations", "sources", "confidence"], "properties": {"identity": {"type": "object", "additionalProperties": false, "required": ["artist", "song", "version", "year", "target_timestamp"], "properties": {"artist": {"type": ["string", "null"]}, "song": {"type": ["string", "null"]}, "version": {"type": ["string", "null"]}, "year": {"type": ["integer", "null"]}, "target_timestamp": {"type": ["string", "null"]}}}, "target": {"type": "object", "additionalProperties": false, "required": ["role", "description", "layered", "layer_count_estimate"], "properties": {"role": {"type": "string"}, "description": {"type": "string"}, "layered": {"type": "boolean"}, "layer_count_estimate": {"type": ["integer", "null"]}}}, "request_type": {"type": "string", "enum": ["named_recording", "named_instrument", "artist_style", "genre_archetype", "unknown"]}, "research_summary": {"type": "string"}, "historical_facts": {"type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["claim", "confidence", "source_url"], "properties": {"claim": {"type": "string"}, "confidence": {"type": "number"}, "source_url": {"type": ["string", "null"]}}}}, "tutorial_recipes": {"type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["source_title", "source_url", "neutral_recipe", "confidence"], "properties": {"source_title": {"type": "string"}, "source_url": {"type": ["string", "null"]}, "neutral_recipe": {"type": "array", "items": {"type": "string"}}, "confidence": {"type": "number"}}}}, "community_consensus": {"type": "array", "items": {"type": "string"}}, "conflicts": {"type": "array", "items": {"type": "string"}}, "synthesis_blueprint": {"type": "object", "additionalProperties": false, "required": ["oscillators", "filter", "amp_envelope", "filter_envelope", "pitch_behavior", "modulation", "voice_mode"], "properties": {"oscillators": {"type": "array", "items": {"type": "string"}}, "filter": {"type": "array", "items": {"type": "string"}}, "amp_envelope": {"type": "array", "items": {"type": "string"}}, "filter_envelope": {"type": "array", "items": {"type": "string"}}, "pitch_behavior": {"type": "array", "items": {"type": "string"}}, "modulation": {"type": "array", "items": {"type": "string"}}, "voice_mode": {"type": "array", "items": {"type": "string"}}}}, "production_blueprint": {"type": "object", "additionalProperties": false, "required": ["stereo", "chorus", "delay", "reverb", "eq", "saturation", "layering"], "properties": {"stereo": {"type": "array", "items": {"type": "string"}}, "chorus": {"type": "array", "items": {"type": "string"}}, "delay": {"type": "array", "items": {"type": "string"}}, "reverb": {"type": "array", "items": {"type": "string"}}, "eq": {"type": "array", "items": {"type": "string"}}, "saturation": {"type": "array", "items": {"type": "string"}}, "layering": {"type": "array", "items": {"type": "string"}}}}, "deepmind_plan": {"type": "object", "additionalProperties": false, "required": ["strategy", "core", "modulation", "fx", "performance", "approximations"], "properties": {"strategy": {"type": "string", "enum": ["historical_core", "recording_match", "functional_approximation"]}, "core": {"type": "array", "items": {"type": "string"}}, "modulation": {"type": "array", "items": {"type": "string"}}, "fx": {"type": "array", "items": {"type": "string"}}, "performance": {"type": "array", "items": {"type": "string"}}, "approximations": {"type": "array", "items": {"type": "string"}}}}, "limitations": {"type": "array", "items": {"type": "string"}}, "sources": {"type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["title", "url", "source_type", "reliability"], "properties": {"title": {"type": "string"}, "url": {"type": "string"}, "source_type": {"type": "string"}, "reliability": {"type": "number"}}}}, "confidence": {"type": "object", "additionalProperties": false, "required": ["overall", "historical", "tutorial", "deepmind_translation"], "properties": {"overall": {"type": "number"}, "historical": {"type": "number"}, "tutorial": {"type": "number"}, "deepmind_translation": {"type": "number"}}}}}
try: ARCHETYPES=json.loads((ROOT/"knowledge"/"sound_archetypes.json").read_text(encoding="utf-8"))
except Exception: ARCHETYPES=[]
class Req(BaseModel):
 prompt:str
 audio_features:dict[str,Any]|None=None
 force_web:bool=False
def norm(s):
 s=unicodedata.normalize("NFKD",s.lower());s="".join(c for c in s if not unicodedata.combining(c));return re.sub(r"[^a-z0-9]+"," ",s).strip()
def route(p):
 q=norm(p);hints=["musica","song","banda","artist","take on me","jump","sweet dreams","a ha","van halen"]
 return "reference_research" if any(x in q for x in hints) else "local_knowledge"
def candidates(p,n=4):
 q=norm(p);w=set(q.split());out=[]
 for a in ARCHETYPES:
  text=norm(" ".join([a.get("name",""),*a.get("aliases",[]),*a.get("tags",[])]));score=.8*len(w&set(text.split()))
  if any(norm(x) in q for x in a.get("aliases",[])):score+=12
  if norm(a.get("name","")) in q:score+=14
  out.append((score,a))
 out.sort(key=lambda x:x[0],reverse=True)
 return [{"id":a["id"],"name":a["name"],"score":round(s,2),"genre":a["genre"],"role":a["role"]} for s,a in out[:n] if s>0]
def parse_text(d):
 if isinstance(d.get("output_text"),str):return d["output_text"]
 for it in d.get("output",[]):
  for c in it.get("content",[]):
   if c.get("type")=="output_text" and isinstance(c.get("text"),str):return c["text"]
 raise ValueError("OpenAI response missing output_text")
async def web_research(prompt,audio):
 key=os.getenv("OPENAI_API_KEY");model=os.getenv("OPENAI_MODEL","gpt-5.6-terra")
 if not key:raise HTTPException(503,"OPENAI_API_KEY não configurada no Vercel.")
 system="""You are a specialist Reference Sound Researcher for Behringer DeepMind. Research named recorded synth sounds before translating them. Evidence priority: manufacturer/artist/producer/engineer; established technical tutorials; multiple independent community sources; isolated anecdote. Separate historical facts from recreations and community claims. Normalize tutorials from Serum, Vital, Pigments, Diva, Juno, Prophet, FM synths or other platforms into synthesis-neutral acoustic functions. Preserve conflicting evidence. Historical core and final-recording match are different goals. DeepMind capabilities: 12 voices; OSC1 saw/pulse; OSC2 pulse/square with Tone Mod; hard sync; analog 2/4-pole VCF; VCA/VCF/MOD envelopes; 2 LFOs; 8-bus Mod Matrix; 32-step Control Sequencer; arpeggiator; 4 FX slots and 35 algorithms; velocity, aftertouch, Mod Wheel, expression. Never output SysEx bytes, NRPN numbers, offsets or invented capabilities. All source URLs must come from actual web research. Return only JSON matching the supplied schema."""
 user=f"User request: {prompt}\nApproximate authorized audio fingerprint: {json.dumps(audio,ensure_ascii=False) if audio else 'none'}\nResearch, normalize, translate semantically, and state limitations/conflicts."
 body={"model":model,"reasoning":{"effort":"medium"},"tools":[{"type":"web_search"}],"include":["web_search_call.action.sources"],"input":[{"role":"system","content":[{"type":"input_text","text":system}]},{"role":"user","content":[{"type":"input_text","text":user}]}],"text":{"format":{"type":"json_schema","name":"reference_sound_research","strict":True,"schema":SCHEMA}}}
 async with httpx.AsyncClient(timeout=120) as c:
  r=await c.post("https://api.openai.com/v1/responses",headers={"authorization":f"Bearer {key}","content-type":"application/json"},json=body)
  if r.status_code>=400:raise HTTPException(r.status_code,r.text[:1000])
 return json.loads(parse_text(r.json()))
def local_result(p):
 cs=candidates(p);
 if not cs:return None
 a=next((x for x in ARCHETYPES if x["id"]==cs[0]["id"]),None)
 if not a:return None
 dm=a.get("deepmind",{});fx=dm.get("fx",[]);t=a.get("temporal",{});perf=a.get("performance",{})
 return {"identity":{"artist":None,"song":None,"version":None,"year":None,"target_timestamp":None},"target":{"role":a["role"],"description":a["name"],"layered":False,"layer_count_estimate":None},"request_type":"genre_archetype","research_summary":f"Resolvido localmente pelo arquétipo '{a['name']}'.","historical_facts":[],"tutorial_recipes":[],"community_consensus":[],"conflicts":[],"synthesis_blueprint":{"oscillators":dm.get("core",[])[:3],"filter":dm.get("core",[])[3:],"amp_envelope":[f"Attack {t.get('attack','contextual')}",f"Release {t.get('release','contextual')}"],"filter_envelope":["Follow archetype spectral/temporal intent"],"pitch_behavior":a.get("movement",{}).get("methods",[]),"modulation":dm.get("modulation",[]),"voice_mode":[a["role"]]},"production_blueprint":{"stereo":[f"Target width {a.get('space',{}).get('width','contextual')}"],"chorus":[x for x in fx if "Chorus" in x],"delay":[x for x in fx if "Delay" in x],"reverb":[x for x in fx if any(k in x for k in ["Hall","Reverb","Plate"])],"eq":[],"saturation":[],"layering":[]},"deepmind_plan":{"strategy":"functional_approximation","core":dm.get("core",[]),"modulation":dm.get("modulation",[]),"fx":fx,"performance":["Mod Wheel: "+", ".join(perf.get("modwheel",[]))],"approximations":a.get("limitations",[])},"limitations":a.get("limitations",[]),"sources":[],"confidence":{"overall":a.get("confidence",.8),"historical":0,"tutorial":0,"deepmind_translation":.9},"route":"local_knowledge","local_archetypes":cs}
@app.get("/api/health")
async def health():return {"ok":True,"archetypes":len(ARCHETYPES),"model":os.getenv("OPENAI_MODEL","gpt-5.6-terra")}
@app.get("/api/archetypes")
async def ar(q:str=""):return candidates(q,8) if q else [{"id":x["id"],"name":x["name"],"genre":x["genre"],"role":x["role"]} for x in ARCHETYPES[:50]]
@app.post("/api/research")
async def research(req:Req):
 p=req.prompt.strip()
 if len(p)<4:raise HTTPException(400,"Prompt muito curto")
 if route(p)=="local_knowledge" and not req.force_web:
  x=local_result(p)
  if x:return x
 x=await web_research(p,req.audio_features);x["route"]="reference_research";x["local_archetypes"]=candidates(p);return x
