# Preview, revision and export


Save and close the MCP-owned project before opening it in the GUI. Launch with `--project` and the **project directory** using the editor host's existing launch mechanism. Report launch/access failures honestly: a window on a remote virtual display is not visible on the user's screen. Saved-project handoff is sufficient; do not promise live synchronized editing.

Use `preview_frame` for spot checks and `export_start` for a short review MP4. Poll `export_status` or bounded `export_wait` calls and report progress/failure. A review render is permitted before final-export approval. Use unique filenames; retain previous previews/exports.

Give the user the preview path and identify the saved revision it represents. Check duration/profile, boundaries/order, text visibility/timing, framing and audio where possible. Distinguish decoded-audio signal checks from listening. WSL audio may be unavailable when its WSLg audio socket is inaccessible; do not change mount policy or infer broken exports from that warning.

Obtain approval of this exact preview before final export, unless already explicitly approved in the conversation. Record the preview identity and native revision. After any saved timeline/text/source/music/caption/framing change, refresh the preview and obtain approval of the changed preview. Reopen the latest saved GUI work; never replace it with an older agent plan.

Immediately before final export, recheck the project/media revision and preview identity against the approval. If changed or unverifiable, stop final export and refresh/review first. Then call `export_start` to a new MP4, monitor completion and probe the actual artifact. Record the result; a successful tool response alone does not establish a correct video.

After failure/disconnection, inspect job status and existing output before retrying. Do not overwrite or delete usable work as cleanup. Publishing is outside this skill.

## Finish with evidence

Report the native project, review preview, final export if approved, checks run, and remaining limitations. Keep host MCP tests, Pi/model behavior, human review and audible playback distinct. Missing approvals leave those steps pending while already authorized inspection and preparation can continue.
