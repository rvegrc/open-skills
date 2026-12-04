# The four P3.express documents

P3.express defines exactly four documents. Keep them short and clear enough that a person
unfamiliar with the project understands them — the manual's own test for archive quality.
Contracts below paraphrase the
[official P3.express manual v2](https://omimo.org/en/modules/p3.express/manual/v2/) by
OMIMO, licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); official
ODT/ODS templates are linked from the manual index. Missing facts are
`TODO: fill from user` slots, never guesses.

Store all project documents in one central place with backup, remote access, and access
control (the manual suggests Nextcloud or CryptPad as open-source options).

## Project Description

Written in A04, revised continuously (A05, A06, B01, C02). From *your organization's*
perspective, not the customer's. Markdown draft skeleton:

```markdown
# Project Description — <project name>
## Purpose and expected benefits
## Expected cost and duration
## Requirements and quality expectations
## Scope
### In scope
### Out of scope
## Stakeholders
| Name/role | Interest in the project | Report format they need |
```

- Optimal detail is lower than practitioners assume — enough to serve alignment, not to
  satisfy a notion of proper project management.
- No empty corporate statements; every sentence must carry meaning.
- Keep a per-stakeholder note on which report format works for them (updated in C01).

## Deliverables Map

Created in A05, refined in B01. A hierarchical breakdown of the product's building
elements — **deliverables, not work**. Name items with noun phrases ("user login page",
not "implement login"). Any format; a Markdown nested list works:

```markdown
# Deliverables Map — <project name>
- Product
  - Deliverable A
    - Deliverable A1 — <short description: scope/quality notes>
    - Deliverable A2
  - Deliverable B
```

- High levels: order by dependencies. Low levels: prioritize by criteria and pick by
  priority rather than a schedule.
- Each deliverable scheduled for the current month gets a **custodian** in B01.
- Adjust the Project Description when the map changes.

## Follow-Up Register

Started in A06; fed continuously by D01, C02 (root causes), C03 (weekly items), E02
(improvement items). One register for risks, issues, and change requests. Markdown draft:

```markdown
# Follow-Up Register — <project name>
| ID | Type (risk/issue/change/lesson/improvement) | Description | Custodian | Response plan | Status | Date |
```

- Record items **immediately** when identified — memory and loose notes lose them.
- Risks are uncertain *events*, not their impacts; descriptions must be specific, never
  generic.
- Responses must be actionable: implementable by the team, measurable by the custodian.
- Custodians spread across the team, not concentrated on a few people.
- Don't overload the register with assessment data; close items within agreed thresholds.

## Health Register

Filled by peer reviews (A07, B02, F03) and satisfaction evaluations (E01, F02).

```markdown
# Health Register — <project name>
## Peer reviews
| Date | Scope (initiation/monthly/closing) | Reviewer | Score | Findings |
## Satisfaction evaluations
| Date | Scope (month/project) | Respondents (count) | Aggregate result | Notes |
```

- Peer review: another project manager or PM expert scores the management activities.
  A low score means redo the weak activities — and find the root cause, not just the fix.
- Satisfaction: anonymous, short questionnaires; record only aggregates. With few
  respondents, individual answers can be identifiable — never review them one by one and
  never reuse personally identifiable items.
