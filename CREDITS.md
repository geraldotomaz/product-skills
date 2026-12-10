# Credits

Most skills here are my own work, written while building DuoAI and other AI products, then rewritten for public use.

The skills below started from agents that I built **together with the DuoAI engineering team**. The public versions are rewritten and generalized, but the original practice was a team effort:

| Skill | Original |
|---|---|
| `backend-engineer` | DuoAI backend agent, written by the DuoAI engineering team |
| `frontend-engineer` | DuoAI web agent, co-written with the DuoAI engineering team |
| `e2e-runner` | DuoAI end-to-end test agent, co-written with the DuoAI engineering team |

These adaptations are published under the MIT license with DuoAI's permission.

Thank you to the DuoAI team for the habits these encode: deterministic shells around LLM cores, five-state screens, contract tests across languages, and reviewing AI-written code like any other code.

Third-party references are linked where they are used (for example the public Arctic Shift Reddit archive in `market-mining`). No third-party skill text is included.

The static skill audits in `docs/evals/SKILL-AUDIT-*.md` use criteria drawn from published work, described in our own words and linked where used: SkillsBench ([arXiv 2602.12670](https://arxiv.org/abs/2602.12670)) for what makes curated skills help or hurt, SkillEval ([arXiv 2608.06891](https://arxiv.org/abs/2608.06891)) for the quality dimensions, and Vercel's agent evals post ([link](https://vercel.com/blog/agents-md-outperforms-skills-in-our-agent-evals)) for skill invocation. The scores are our own judgment, not those papers' metrics.

The benchmark charts in `docs/assets/` follow the data-viz rules of [Hallmark](https://github.com/nutlope/hallmark) (MIT): one accent series against a neutral baseline, a display face instead of the system face, tabular numerals, bars rounded only at the data end, no tracked-caps labels. No Hallmark text or code is included.
