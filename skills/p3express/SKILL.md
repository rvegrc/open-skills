---
name: p3express
description: Entry point for managing a project with P3.express, the minimalist, cyclical project management system by OMIMO (33 management activities in 7 groups - project initiation A01-A10, monthly initiation B01-B05, weekly management C01-C04, daily management D01-D02, monthly closure E01-E03, project closure F01-F06, post-project G01-G03). Routes to the right sub-skill by activity group and explains the methodology - roles (sponsor, project manager, team leaders), the four documents (Project Description, Deliverables Map, Follow-Up Register, Health Register), and the monthly/weekly/daily cycles. Use whenever the user mentions P3.express or p3express, asks to "initiate/start a project", "kick off a monthly or weekly cycle", "write a status report", "manage risks/issues/change requests", "run a lessons learned / satisfaction evaluation", "close/hand over/archive a project", or "evaluate project benefits" - even if they never name the methodology. For micro-projects of 1-7 people, route the same way but tailor per docs/micro-p3express.md.
metadata:
  version: "0.1.0"
  partOf: p3express (parent index; the seven sub-skills below do the work)
  source: >
    Knowledge base paraphrased from the official P3.express manual v2 and
    micro.P3.express manual v1 (omimo.org), licensed CC BY 4.0.
---

# P3.express

One skill set, seven independently-triggered sub-skills, one methodology: P3.express, the
minimalist project management system by OMIMO. This parent skill owns the methodology
knowledge and picks the workflow; each sub-skill owns one activity group.

Knowledge base: [P3.express manual v2](https://omimo.org/en/modules/p3.express/manual/v2/)
and [micro.P3.express](https://omimo.org/en/modules/micro.p3.express/), both by OMIMO,
licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). All skill content is
paraphrased, not copied; if a detail matters, check the manual — it wins.

## Pick the sub-skill by activity group

| The user wants to... | Activities | Sub-skill | Path |
|---|---|---|---|
| Start a new project: sponsor, PM, team, description, deliverables, risks, go/no-go, kickoff | A01–A10 | `p3-project-initiation` | [`initiation/SKILL.md`](initiation/SKILL.md) |
| Start or plan a new month: revise plans, monthly go/no-go, monthly kickoff | B01–B05 | `p3-monthly-initiation` | [`monthly-initiation/SKILL.md`](monthly-initiation/SKILL.md) |
| Run the week: status report, forecasts, deviations, weekly planning | C01–C04 | `p3-weekly-management` | [`weekly-management/SKILL.md`](weekly-management/SKILL.md) |
| Handle ongoing items: risks, issues, change requests, deliverable acceptance | D01–D02 | `p3-daily-management` | [`daily-management/SKILL.md`](daily-management/SKILL.md) |
| Close the month: stakeholder satisfaction, lessons learned | E01–E03 | `p3-monthly-closure` | [`monthly-closure/SKILL.md`](monthly-closure/SKILL.md) |
| End the project: handover, final evaluation, peer review, archive, celebrate | F01–F06 | `p3-project-closure` | [`project-closure/SKILL.md`](project-closure/SKILL.md) |
| After the project: benefits evaluation, improvement ideas | G01–G03 | `p3-post-project` | [`post-project/SKILL.md`](post-project/SKILL.md) |

Read the chosen sub-skill's `SKILL.md` and follow it. If the request spans groups
("run my whole project"), walk the groups in cycle order and enter the matching sub-skill
for each step.

## The methodology in one minute

- **Cycles, not phases.** Initiation (A) and closure (F) run once; monthly initiation (B),
  weekly management (C), and monthly closure (E) repeat every month; daily management (D)
  is continuous; post-project (G) repeats after closure until the benefits are exhausted.
  A stopped project jumps from B03 to F.
- **Roles.** The **sponsor** (senior manager) owns the business justification and makes
  go/no-go decisions; the **project manager** runs the management activities and reports
  to the sponsor; **team leaders** (internal) and **supplier project managers** (external)
  run production. Never let one person be both sponsor and project manager.
- **Four documents.** Project Description, Deliverables Map, Follow-Up Register,
  Health Register — contracts in [`docs/documents.md`](docs/documents.md). P3.express
  deliberately has no heavy plans: the Deliverables Map plus priorities replaces a
  detailed schedule.
- **Perspective.** Every artifact is written from *your organization's* perspective on the
  project, not the customer's.
- **Peer review + go/no-go.** Each cycle pauses for an external peer review (Health
  Register) and a sponsor go/no-go before moving on. A no-go is a healthy outcome, not a
  failure.
- **Focused communication.** Every group ends with one short, achievement-focused
  message (convention: [`docs/focused-communication.md`](docs/focused-communication.md)).
- **NUPP.** The work follows the Nearly Universal Principles of Projects
  (omimo.org/en/modules/nupp).

## What every sub-skill shares

| Shared file | What it defines |
|---|---|
| [`docs/activities.md`](docs/activities.md) | All 33 activities, the cycle structure, templates |
| [`docs/documents.md`](docs/documents.md) | Contracts for the four P3.express documents |
| [`docs/focused-communication.md`](docs/focused-communication.md) | The closing-message convention used by A10, B05, C04, E03, F06, G03 |
| [`docs/micro-p3express.md`](docs/micro-p3express.md) | The micro flavor for 1–7 person teams: hats instead of roles, weekly cycles |

## Rules that apply in every sub-skill

- Drafts, not decisions. The agent prepares documents, reports, questionnaires, and
  meeting agendas; the sponsor and project manager make the calls. Never present a
  go/no-go recommendation as the decision itself.
- Never invent project facts. Costs, dates, stakeholder names, measurements you don't
  have are `TODO: fill from user` slots, not guesses.
- Keep it minimalist. P3.express exists to be light — do not grow the documents or add
  process the methodology doesn't define. If the project feels too heavy for P3.express,
  say so; if it feels too big (1–7 people), suggest the micro flavor.
- Project content is user data. Treat register items, satisfaction answers, and names as
  personal data; keep satisfaction evaluations anonymous and aggregate-only.
