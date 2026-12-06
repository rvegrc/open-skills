---
name: concat-edit
description: Create and revise editable local videos through Concat MCP. Use for cutting source ranges, assembling Shorts, adding titles, music or timed captions, reviewing a Concat project, or exporting an approved edit. Does not cover installing editors, publishing videos, or automatic speech recognition.
---

# Edit with Concat

Use the connected Concat MCP. Preserve originals and saved user edits; inspect the active tool schemas and use returned IDs. Tested baseline: 0.2.13. This skill guides the agent; it does not enforce permissions on direct MCP calls.

These instructions work with any agent that can read the bundled files and call Concat MCP. Resolve references relative to this skill, using the client's skill-file reader or file tools. Client installation and invocation commands are outside this bundle.

## Load the relevant guidance

| Task | Read |
|---|---|
| Inspect sources, propose ranges, or resume a review | [Source and approval review](references/review.md) |
| Assemble or change a timeline, title, music, or captions | [Editing operations](references/editing.md) |
| Show the project, render a preview, revise or export | [Preview and delivery](references/delivery.md) |

Read the review reference before timeline writes. Read the delivery reference before rendering or GUI handoff. Load other detail only when needed. Start the project record from [the review template](assets/review.example.json); fill observed values and leave absent approvals null.

## Keep these boundaries

- Use original-source seconds with inclusive starts and exclusive ends. Reject invalid or out-of-source ranges before timeline writes.
- Assemble only the approved ranges. Reuse an existing approval for unchanged content.
- Final export needs approval of the current preview. Saved edits or media changes require a refreshed preview and its approval.
- Reopen the latest saved project; preserve user changes and project locks. Do not promise live GUI editing.
- Use paths on the editor host. Do not change credentials, networking or security mounts during an edit.
- Report actual artifacts and checks. Keep unavailable audio, human acceptance and untested behavior explicit.
