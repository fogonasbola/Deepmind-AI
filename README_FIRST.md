# DEEPMIND AI — v0/Vercel Starter v1

## Recommended workflow
1. Put this folder in a GitHub repository.
2. Import the repository into v0 or Vercel.
3. In v0, paste `V0_MASTER_PROMPT.md` and ask it to preserve the existing project structure.
4. Set Vercel environment variable `OPENAI_API_KEY`.
5. Recommended starting model: `OPENAI_MODEL=gpt-5.6-terra`.
6. Run locally with `vercel dev` so Next.js and FastAPI share one origin.

## Included
- runnable Next.js UI;
- FastAPI backend in `api/index.py`;
- OpenAI web research + Structured Output;
- local Sound Archetype routing;
- browser-side authorized audio fingerprint;
- Knowledge Base v3;
- Reference Sound Reconstruction architecture;
- SoundIntent/Patch Critic assets;
- acceptance tests;
- next-module boundary for semantic parameter planning.

## Intentionally deferred
Raw `.syx` generation is not wired into this MVP. The previously researched deterministic compiler belongs after the semantic planner and critic, not inside the AI researcher.
