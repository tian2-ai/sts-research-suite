---
name: sts-rules-wizard
description: >
  Triage Regeneron STS 2027 compliance: Task 7 Rules Wizard approvals and uploads, Task 5 support,
  payment, conflict and AI disclosures, report citation rules, and individual-project eligibility.
  Produces a verification checklist without giving legal or institutional approval. Use for IRB,
  IACUC, PHBA, human participants, tissue, vertebrate animals, hazards, forms, AI disclosure,
  paid programs, conflicts, "STS 合规", "需要 IRB 吗", or "AI 怎么披露".
allowed-tools: Read, Grep, Glob, Bash, Skill
---

# STS Rules Wizard

Triage; do not certify. The student's IRB/IACUC/institution and Society for Science decide whether
documentation and timing satisfy the rules.

## Currency gate

This copy was audited on **2026-08-19** for STS 2027. Rules Wizard is **Task 7**, disclosures are
**Task 5**, and the report is **Task 8**. Read the current Official Rules, Documentation Summary,
AI Usage Chart and live application when available. Do not use 2026 Task 3/4/5 question numbers.

## Workflow

### 1. Identify research timeline and setting

Ask one question at a time: project dates; school/home/RRI setting; when data/materials were first
obtained; when approvals occurred; and whether the entered work is part of a larger project.
Approval after research began may not cure a pre-approval requirement.

### 2. Screen every rules body

Use `references/task3-decision-tree.md` as a subject-matter checklist (the filename is legacy):

- human participants, surveys, interventions or identifiable/private data;
- human tissue/cell lines and source documentation;
- vertebrate animals;
- potentially hazardous biological agents;
- hazardous chemicals, devices, activities or controlled/prescription substances;
- work at a Regulated Research Institution;
- wildlife/fieldwork or other permits.

For each trigger, output: apparent rules body, pre/post-review concern, required evidence to locate,
and the official/person who must confirm it. Never declare "exempt" solely from the chat.

### 3. Audit Task 5 disclosures

Read `references/disclosures-and-dq.md`. Build a ledger for:

- all research and application support, including paid programs/coaching (Q6 support narrative is
  200 words in the 2027 questions);
- real or perceived conflicts and family/mentor relationships;
- every AI use in research, report and application (Task 5 AI selection plus detailed 200-word
  disclosure when applicable);
- consistency with Task 6 attribution, report acknowledgments, recommendation and Ethics Statement.

Disclosure is not an invitation to use AI in a prohibited way. Apply the official AI Usage Chart:
limited brainstorming/refinement or minor grammar assistance may be allowed with required records
and attribution, while AI initial drafting of the research plan, abstract, paper/poster, conclusions
or citations is not allowed. When a use is ambiguous, stop and direct the entrant to STS staff.

### 4. Audit Task 8 report mechanics

Confirm against the current report guide:

- original research with results; no literature-review-only or plan-only submission;
- ≤20 pages under the guide's inclusion/exclusion rules and ≤4 MB;
- filename `LASTNAME.FIRSTNAME.ZIPCODE`;
- selectable text rather than a scanned-image document;
- every figure, table, graph and image cited, including student-created visuals;
- no load-bearing live links outside the bibliography.

Route detailed report review to `/sts-research-report-coach`.

### 5. Produce an unresolved-risk checklist

Use PASS only for evidence observed. Use NEEDS DOCUMENT, NEEDS INSTITUTIONAL CONFIRMATION, or
NEEDS STS CONFIRMATION when appropriate. Include the responsible person and due date.

## Output format

```text
STS 2027 COMPLIANCE TRIAGE

TASK 7 RULES BODIES
Human participants: PASS | TRIGGERED | NEEDS CONFIRMATION — evidence/action
...

TASK 5 DISCLOSURES
Support/payment: ...
Conflicts: ...
AI use + records: ...

TASK 8 REPORT
Pages/file/name/text/citations/links: ...

UNRESOLVED RISKS
1. owner · evidence needed · official confirmation path · deadline
```

## Guardrails

- Never fabricate approval dates, forms, signatures or exemption status.
- Never advise retroactive paperwork as if it repairs a missing pre-approval.
- Never help hide payment, support, conflicts, AI use or another person's contribution.
- Do not quote remembered question numbers when the current application can be checked.

## Official sources

- `https://www.societyforscience.org/regeneron-sts/application-requirements/`
- `https://sspcdn.blob.core.windows.net/files/Documents/SEP/STS/2027/Application/Official-Rules.pdf`
- `https://sspcdn.blob.core.windows.net/files/Documents/SEP/STS/2027/Application/Documentation-and-Paperwork.pdf`
- `https://sspcdn.blob.core.windows.net/files/Documents/SEP/STS/2027/Application/AI-Usage-Chart.pdf`
- `https://sspcdn.blob.core.windows.net/files/Documents/SEP/STS/2027/Application/Research-Report-Guidelines.pdf`

Content baseline: STS 2027, verified 2026-08-19.

