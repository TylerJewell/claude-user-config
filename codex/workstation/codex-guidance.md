## Workstation projects

When working in a project mapped in `~/.config/dev-station/config.json` or asked to find work on the workstation, use the local `station` launcher. Leave unrelated sessions local. Do not print the private connection profile.

- On the first workstation connection, use `station discover` to compare projects with this laptop. Use `station pull NAME` to bring down a requested missing project from the workstation. Do not automatically clone from the upstream host. Preserve local changes. Reconcile divergent histories with the user.
- In a mapped checkout, run `station job . JOB` or `station run . 'COMMAND'` for builds, tests and analysis. The dot selects the current checkout. Use `station get . REMOTE_PATH NEW_LOCAL_PATH` to collect reports. Each pane must use its own checkout. Keep the editor and Git operations local.
- The build copy includes tracked edits. Stage only intended new files. A build does not publish changes to other laptops. After an authorized local commit in a managed project, use `station save .` from that checkout to advance its workstation history. Pushing upstream is a separate action. Do not commit just to transfer work without authorization.
- Keep active work in the foreground and let the workstation's idle timer handle shutdown. Other sessions may be using it. Do not stop the whole machine unless asked.
