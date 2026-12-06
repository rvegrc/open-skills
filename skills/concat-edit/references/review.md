# Inspect and review source ranges

## Workspace

- Call `concat_version`. Report version, `mcp.mode`, and accessible write roots. Use the existing connection; do not reconfigure credentials, mounts, or networking during an editing request.
- Paths passed to Concat belong to the editor host. Local WSL Concat uses absolute Linux paths; Windows Concat needs Windows paths. Verify remote sources with `media_probe`; a local shell cannot establish that a remote Windows file exists.
- Verify duration, streams, resolution and frame rate before proposing cuts. Preserve originals. Use a fresh project/output directory; reopen saved work for revisions rather than recreating it.
- In 0.2.13, `window` mode reaches the GUI automation service but cannot edit the project displayed in the GUI. Ask the user to save/close a locked project. Do not bypass the lock by switching engines.

## Range review

Keep one `review.json` beside the generated project using an available file tool. If the client cannot write there, provide the record as a downloadable artifact and state where it was actually saved; do not claim a chat attachment was written on the editor host. If no persistent artifact capability is available, show the record and leave durable-record acceptance pending. Record source paths and identities, duration, editor version/mode, ordered ranges, time convention, output profile, approvals, native project path/revision, preview and final artifact paths. Use SHA-256 when the agent can read the files; otherwise record editor-side metadata and disclose the weaker identity check. Never claim an unperformed hash check.

Coordinates are **original-source seconds, start inclusive and end exclusive**. Retain subsecond precision. Require `0 <= start < end <= source duration`; reject missing, nonnumeric or nonfinite values before timeline writes. Default Shorts to 1080×1920; preserve source dimensions/aspect for full-length edits unless requested otherwise.

Present the source ranges in timeline order, their durations and total, text plans, and crop/fit choice. Ask for approval of the exact proposal unless it was already approved in the conversation. Record the approved content and user-message reference or timestamp. Inspection can proceed while approval is pending; assembly cannot. Silence, finding/opening a project, and progress requests are not approvals. Changed proposals need matching approval.

## Review-record template

Copy `../assets/review.example.json` from this reference directory into the new output directory as `review.json`. Fill only observed values. Empty or null fields mean unknown/pending, never approved. Store the exact reviewed proposal and explicit approval-message reference; do not paste sample approvals. Use existing file tools, not a new workflow service.

For setup failures, consult the official [Concat MCP guide](https://github.com/jub0t/Concat/blob/v0.2.13/docs/MCP.md). Do not assume a shell, local filesystem or Pi-specific configuration is available in every client.
