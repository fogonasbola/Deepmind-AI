# DeepMind AI Architecture

Prompt → Semantic Router → Local Knowledge OR Internet Reference Research → SoundIntent / ReferenceSoundBlueprint → Audio evidence fusion → DeepMind Semantic Parameter Planner → Patch Critic → deterministic SysEx compiler → optional physical-hardware feedback loop.

## Runtime
- Next.js: UI, local audio fingerprint, blueprint export.
- FastAPI: routing, OpenAI web research, future DSP gateway and cache.
- Knowledge JSON: preserved and versioned, not hardcoded into components.

Named recordings research first. Generic sound archetypes resolve locally first.
