# Share projects and run builds on a durable AWS workstation

Keep Codex, editing, sign-in and upstream collaboration on your laptop. The workstation holds saved Git history and a build directory for each laptop and project. You can start on one laptop, save a commit to the workstation and continue on another laptop without contacting the upstream Git host.

```text
Laptop A                     Workstation on EBS                Laptop B
Git commits ---- save ---->  ~/station-library/demo.git -- pull --> checkout
                                |                  |
tracked edits -> build A <------+                  +----> build B <- edits
                   |                                         |
Codex <------ tests and logs                    tests and logs ----> Codex

              30 minutes idle -> stop -> resume with files intact
```

## From an enrolled laptop

```powershell
station status
station discover
station pull demo
station job demo test build
station run demo 'mvn -B -ntp test'
station get demo target/report.json .\report.json
```

Use the name from your private profile in place of `demo`. The first job starts a stopped machine and waits for SSH. A named batch shares one connection and stops on the first failed job. `station shell demo` accepts one command per line. Every line runs in a fresh Bash process at the project root with an updated snapshot. Type `exit` to disconnect. Leave builds in the foreground. Use `station start` to check access without syncing and `station sync demo` to sync without building.

## Find work and move between laptops

Each workstation connection requests an inventory. Enrollment, `station start` and `station discover` display the comparison with local checkouts. A status check only queries AWS and leaves a stopped machine asleep. The inventory includes managed projects, visible Git checkouts under the remote home directory outside cache and tool directories, and standalone station build snapshots. It skips arbitrary folders and symlink aliases.

| Result | What to do |
|---|---|
| missing | Use `station pull demo` for a project you need. It defaults to `~/station/demo`. |
| current | Continue locally. A suffix of `+ edits` indicates unsaved changes. |
| pull available | Use `station pull demo` from a clean checkout. |
| local ahead | For a managed project, use `station save demo` to share commits. |
| compare histories | Inspect both histories before merging. A pull will refuse a non-fast-forward. |
| local only | A mapped build checkout has no saved project under this name. |

To add a managed project, review the history and run `station save demo --root C:\src\demo` with a clean Git checkout. This shares the commits reachable from HEAD. Local secrets in history must be removed before sharing. Use `--include-recipe` only after reviewing the private mapping's job commands, environment and tool paths for secrets. Future pulls of this project retrieve that recipe. Recipes execute on the workstation. Do not run untrusted recipes.

In a mapped checkout, `station job . test` uses that directory's project. A job syncs tracked edits for the build only. Commit locally, then use `station save .` to make the commits available on another machine. The workstation atomically checks the previous tip and accepts only fast-forwards. Pull refuses to take over an existing unmapped directory, overwrite dirty work or reset a branch. A new checkout starts on a local `station/NAME` branch without a GitHub remote. Keep upstream pushes and PRs separate.

Read-only entries export the current committed HEAD of existing remote checkouts. Their uncommitted changes stay in place. A build snapshot exports only its last synchronized tree into a new local commit without prior history. To save independent work use a new managed project name. Build outputs stay in `~/station-builds/CLIENT/PROJECT`.

## Run several Codex sessions on Windows

Install Windows Terminal and the Codex CLI with `codex.cmd` on PATH. From an enrolled laptop, run the following for eight panes in two windows, or six panes across two tabs in one window.

```powershell
station desktop demo --count 8 --windows 2 --launch
station desktop demo --count 6 --windows 1 --launch
```

Omit `--launch` to prepare the checkouts and print the commands. Each pane gets a distinct managed copy such as `demo-01`, its own local checkout and an isolated build directory. Existing copies resume their own history. To start a separate task by hand use `station fork demo demo-experiment`. On subsequent launches the copies do not automatically incorporate new commits from demo. Integrate reviewed commits explicitly. Keep each pane in a different checkout. The two windows can be moved to separate monitors.

SSH setup takes turns while temporary access rules change. After setup the jobs run concurrently. The workstation serializes access to each build directory by rejecting overlapping commands there. These sessions share a Linux user, CPU, disk, caches and network ports. Use distinct ports for simultaneous servers. Avoid stopping the instance while another session is active.

## Enroll a laptop

1. Install Python 3.10+, Git, OpenSSH (including ssh-keygen), AWS CLI v2 and boto3. Configure an IAM Identity Center profile using the corporate sign-in page. Use the same Python installation for boto3 and the launcher.
2. Keep this checkout on disk. From this directory, run the following in PowerShell. On macOS or Linux use `python3` in place of `py -3`.

   ```powershell
   py -3 -m pip install boto3
   py -3 install.py --codex
   aws sso login --profile your-sso-profile
   station enroll --profile your-sso-profile --region us-west-2
   ```

3. Add `~/.local/bin` to PATH if needed. If `station` is missing, run the last command again. Use the same SSO identity, account and region as the initial registration. The optional `--codex` flag installs [scoped guidance](codex-guidance.md) into the user AGENTS file. Restart existing Codex sessions to pick it up.
4. Enrollment reads an encrypted connection descriptor from [AWS Systems Manager Parameter Store](https://docs.aws.amazon.com/systems-manager/latest/userguide/systems-manager-parameter-store.html). It creates a unique laptop ID and shows the discovered projects. Run `station pull demo` for each desired project. The private config remains at `~/.config/dev-station/config.json`. Existing enrolled clients can go straight to `station discover`.

For a new workstation without a registration, skip enrollment on the first laptop. Fill in the private config from [the example](config.example.json). Obtain the verified host key through a trusted console using `cut -d' ' -f1,2 /etc/ssh/ssh_host_ed25519_key.pub`. Run `station status` and `station start`, then `station register --profile your-sso-profile --region us-west-2` once. This creates an SSM Standard SecureString under `/dev-station/` keyed by the caller name. It stores the instance ID, dedicated group, pinned public host key, timer, instance type and OS user. It excludes laptop paths, project contents and credentials. Restrict parameter write access to trusted administrators because the descriptor pins the host identity. The caller needs SSM read and decryption access for enrollment and write access for registration. Registration will not overwrite an existing record.

## Workstation requirements

Use an existing single-user, EBS-backed Ubuntu instance with a public IPv4 address when running, encrypted storage, OS shutdown behavior set to **stop**, EC2 Instance Connect, Git, Python 3.10+, systemd and your build tools. Use an isolated security group with no permanent SSH ingress. The laptop's role needs EC2 instance and attribute reads, interface and rule reads, start and stop, temporary group ingress grants and revocations, and EC2 Instance Connect key submission for the chosen user. Scope access to the workstation. AWS documents [Instance Connect](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-connect-methods.html) and [OS shutdown behavior](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Using_ChangingInstanceInitiatedShutdownBehavior.html).

The launcher checks the configured machine, creates a temporary key and grants port 22 only to the laptop's current public IPv4 /32. It checks the pinned host key and revokes the rule after the handshake, before sending project data. It disables SSH agent forwarding. It never copies your home directory or AWS credentials. Only run trusted projects on this machine. A remote build runs as the workstation user.

### Stop after 30 idle minutes

For a **fresh dedicated machine**, first confirm OS shutdown stops the instance. Copy `worker.py` and `install-idle.sh` through a trusted admin channel. As the workstation user run `bash install-idle.sh` with sudo available. Set the laptop timer field to `dev-station`. The timer checks once a minute. Active foreground commands hold a shared lock, even during silent work. Finishing a command resets the 30-minute clock. An open, unused connection, a separate SSH terminal or a call to `station status` does not renew it. The standard timer only monitors station work.

If the workstation already has the compatible `feedback-stop.timer` pilot service, keep it and select `feedback-stop`. This variant also observes supported processes and terminal activity. During work, the launcher updates `~/.feedback-activity` every 15 seconds. Both timers run on the server independently of the laptop or SSO session. Install only one. Shutdown may occur one polling interval after the threshold. A hung foreground job can keep the instance running. Use `station stop` once work finishes to avoid paying for the idle period. This explicitly stops the whole machine. Storage charges continue while stopped.

## Source and recovery

- Each build sync creates a Git tree from a temporary index. Tracked edits and deletions are included. Stage new files with `git add` first. Check for sensitive tracked files before syncing. A filename filter is only a precaution. Untracked files, local remote URLs and Git configuration stay local. Build sync supports plain files in SHA-1 repositories. No submodules, symlinks or Git LFS hydration.
- The build directory has a Git index and a tree reference without a checked-out branch. Jobs that require Git history need a different checkout. Build outputs survive. Previous snapshot objects can remain on the volume. Check disk usage periodically.
- If a remote file was edited, sync refuses to overwrite tracked changes. Use `station run demo --remote-only 'git diff-files --name-only'` to inspect it and `station get demo path/to/file ./recovered-file` to recover a file into a new path. Reconcile the local copy first. Restore only the reviewed remote path from its saved index, or map a fresh project name for a new copy. Downloads never overwrite a local file.
- After a dropped session, check state before retrying commands with side effects. Use `station cleanup` after an interrupted connection to revoke leftover port 22 rules belonging to this client. If login expires, renew with `aws sso login --profile your-sso-profile`. Investigate any host key change from the trusted console.
- Stopping preserves EBS. Terminating may delete it. Keep source and important reports backed up separately. Recover on a replacement instance by verifying its identity, provisioning tools and the timer, updating the private profile and syncing from the laptop.

Run `py -3 -B -m unittest -v` here for offline client tests. Linux also exercises the timer boundary, silent-job lock and remote edit protection.
