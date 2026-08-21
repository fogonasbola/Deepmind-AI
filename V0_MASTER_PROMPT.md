# v0 MASTER PROMPT — DEEPMIND AI REFERENCE

Use the files in this repository as the foundation. Build and polish a production-oriented app called **DeepMind AI Reference** using Next.js 16 + React 19 + TypeScript and the existing FastAPI backend in `api/index.py`. Target one Vercel project. Do not remove or hardcode away `/knowledge`.

## Product promise
The user types what they want to hear. Example: `Quero o lead da música Take On Me do a-ha`. For named recordings, research the web first; for general concepts, use local Sound Archetypes first.

## Required pipeline
Prompt → router → local knowledge OR web reference research → synthesis-neutral recipe → semantic DeepMind plan → limitations/conflicts → Blueprint JSON.

Do NOT generate raw SysEx in this MVP. Preserve the integration point for the existing deterministic SysEx compiler.

## Backend rules
Use existing `/api/research`, `/api/health`, `/api/archetypes`. Keep OpenAI server-side only. Environment: `OPENAI_API_KEY`; `OPENAI_MODEL` default `gpt-5.6-terra`. Named-reference research must use OpenAI Responses API + `web_search` + strict JSON schema. Separate historical facts, tutorials and community consensus. Normalize tutorials made on any synth into acoustic/synthesis-neutral concepts. Preserve conflicts. Do not output NRPN, SysEx bytes or offsets.

## DeepMind constraints
12 voices; OSC1 Saw/Pulse; OSC2 Pulse/Square + Tone Mod; hard sync; analog VCF 2/4-pole; VCA/VCF/MOD envelopes; 2 LFOs; 8-bus Mod Matrix; 32-step Control Sequencer; arp; 4 FX slots/35 algorithms; performance controllers. Historical emulation should intentionally restrict capabilities absent from the original; recording recreation may use extra resources to mimic production/layers.

## UI
Dark, minimal, musical, mobile-first. Keep the current one-page flow and improve typography/hierarchy rather than adding technical clutter. Main prompt, example chips, optional authorized audio upload, one CTA. Loading steps: Identifying / Researching / Normalizing / Translating / Reviewing (no fake percent). Result cards: identity/confidence, evidence/conflicts, neutral recipe, production, DeepMind plan, limitations, sources, Blueprint JSON export. Advanced raw JSON only in a collapsible drawer.

## Audio MVP
Use the existing browser-side fingerprint only. Never rip YouTube audio. Explain that audio features are approximate and do not reveal original knob values.

## Knowledge preservation
Use `knowledge_v3.json`, `sound_archetypes.json`, `soundintent_v2.schema.json`, `patch_critic_v2.json`, and `reference_architecture.json`. Local examples such as worship pad or reggae organ should resolve without web if confidence is high. Named songs should research.

## Acceptance tests
1. `Quero o lead da música Take On Me do a-ha` → reference research; cites sources; separates Juno/historical evidence from recreation hypotheses; semantic DeepMind plan; no raw bytes.
2. `Quero um pad worship angelical com coral e shimmer` → local archetype viable; shimmer is pitch-shifted component + long reverb; choir-like limitation preserved.
3. `Quero um organ bubble roots reggae` → Roots Reggae Organ Bubble should rank strongly; rhythmic role outranks synth complexity.
4. Missing OPENAI_API_KEY on named song → clear error, no fabricated result.

## Security
No `NEXT_PUBLIC_` secret. API keys server-only.

## Future module
Do not implement raw SysEx now. Keep `docs/NEXT_SEMANTIC_PARAMETER_PLANNER.md` as the next engineering boundary.
