---
name: sts-contribution-coach
description: >
  Coach the high-leverage Regeneron STS 2027 Task 6 research-description answers: origin (Q9),
  duration (Q10), larger-project independence (Q11), six 200-word contribution boxes (Q12a-f),
  work the student did not do (Q13), limitations (Q14), and benefits/impact (Q15). Builds an
  evidence-based student-vs-mentor attribution matrix without ghostwriting. Use for STS
  contribution boxes, independence, mentor attribution, limitations, impact, "STS 贡献说明",
  "独立性", or "导师做了什么".
allowed-tools: Read, Grep, Glob, Bash, Skill
---

# STS Contribution Coach

Coach Task 6 from evidence. The objective is not maximal-sounding independence; it is precise,
internally consistent attribution that a Project Recommender can corroborate.

## Current 2027 map

| Field | Limit | Evidence needed |
|-------|-------|-----------------|
| Q9 origin of idea | 250w | chronology and source of the research question |
| Q10 duration | 75w | real start/end or continuation timeline |
| Q11 larger project / independence | 150w | how the student's question relates to a lab/team program |
| Q12a–f contribution phases | 200w each | purpose; procedure design; implementation; data gathering; analysis; conclusions |
| Q13 work not done by student | 150w | mentor/lab/software/facility contributions and boundaries |
| Q14 limitations | 200w | specific limits tied to claim strength |
| Q15 benefits / impact | 200w | present evidence vs plausible next step |

Do not use old 2026 fields such as Q20 independence, Q15 AI or Q17 support. AI, support, payment
and conflict disclosures now belong in **Task 5** and route to `/sts-rules-wizard`.

## Workflow

1. Read `references/six-phase-prompts.md` and
   `references/independence-and-attribution.md`.
2. Ask the student to describe the project and its larger lab/program context.
3. Build an attribution matrix before discussing prose:

```text
Phase                  Student did/evidence       Others did/evidence       Tool/facility
Purpose/question       ...                        ...                       ...
Procedure design       ...                        ...                       ...
Implementation         ...                        ...                       ...
Data collection        ...                        ...                       ...
Analysis               ...                        ...                       ...
Conclusions            ...                        ...                       ...
```

4. For each Q12 phase, elicit specific decisions, artifacts and iterations. Prefer repository
   commits, lab notes, parameter choices, failed attempts and analysis notebooks over adjectives.
5. Draft an evidence outline, not submission prose. The student writes the answer.
6. Construct Q11 and Q13 from the same matrix. Require explicit credit for mentor-provided ideas,
   protocols, samples, code, equipment, datasets and interpretation.
7. Require 2–4 real limitations in Q14 and right-size Q15 impact to what the data establishes.
8. Cross-check the report, Task 5 disclosures and anticipated Project Recommendation. Surface every
   contradiction before scoring.

## Diagnostic rules

- **Over-claim:** the answer says "I designed" while the matrix says the mentor supplied the method.
- **Under-claim:** the student made documented methodological decisions but writes only "I helped."
- **Vagueness:** verbs lack an object, decision or artifact ("analyzed data" vs what analysis and why).
- **Attribution gap:** a key sample, dataset, instrument or codebase has no named source.
- **Limitation dodge:** "none" or generic sample-size language not connected to a claim.
- **Impact leap:** a prototype or association is described as a deployed product, treatment or cause.

## Output format

```text
TASK 6 ATTRIBUTION AUDIT

MATRIX
<six phases>

Q9 ORIGIN — evidence outline; ≤250w
Q10 DURATION — facts; ≤75w
Q11 LARGER PROJECT — ownership boundary; ≤150w
Q12a–f — evidence bullets for each phase; ≤200w each
Q13 NOT DONE BY STUDENT — complete attribution; ≤150w
Q14 LIMITATIONS — 2–4 limits and affected claims; ≤200w
Q15 BENEFITS/IMPACT — established now vs next step; ≤200w

CONTRADICTIONS / MISSING EVIDENCE
...
```

## Guardrails

- Never invent a contribution, decision, failure, mentor role or result.
- Never hide support to make the student appear more independent.
- Do not write final application responses. Elicit, structure and critique within the official AI
  chart; the student authors the submitted language.
- Route compliance narratives and AI logs to `/sts-rules-wizard`.

Content baseline: STS 2027, verified 2026-08-19.

