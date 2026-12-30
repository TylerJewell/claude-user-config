# Run builds on a durable AWS workstation

Keep Codex, the editor, the Git checkout and sign-in on your laptop. Use `station` to send a snapshot of a project's tracked files to a dedicated Ubuntu EC2 instance. Run Linux commands there and read the output and exit status locally. EBS keeps build caches and reports across stops.

```text
Laptop                          Dedicated EC2 instance
  editor -> Git working tree
                |  changed objects over SSH
  Codex -> station -----------------> ~/dev-station/demo
         |      ^                       | build and test
         |      +-- output, status -----+ cached tools and dependencies
         |      +-- station get --------+ generated reports
         +-- local SSO -> start          |
                                         +-- 30 minutes idle -> stop
```

## From an enrolled laptop

```powershell
station status
station job demo test build
station run demo 'mvn -B -ntp test'
station get demo target/report.json .\report.json
station stop
```

Use the name from your private profile in place of `demo`. The first job starts a stopped machine and waits for SSH. A named batch shares one connection and stops on the first failed job. `station shell demo` accepts one command per line. Every line runs in a fresh Bash process at the project root with an updated snapshot. Type `exit` to disconnect. Leave builds in the foreground. Use `station start` to check access without syncing and `station sync demo` to sync without building.

For Codex, specify the project and the jobs when starting work. For example, "Edit locally in demo. Run the test and build jobs with station. Fetch the report and summarize any failures." Keep Git commits, pushes and reviews local. No global change redirects commands automatically.

## Enroll a laptop

1. Install Python 3.10+, Git, OpenSSH (including ssh-keygen), AWS CLI v2 and boto3. Configure an IAM Identity Center profile using the corporate sign-in page. Use the same Python installation for boto3 and the launcher.
2. Keep this checkout on disk. From this directory, run the following in PowerShell. On macOS or Linux use `python3` in place of `py -3`.

   ```powershell
   py -3 -m pip install boto3
   py -3 install.py
   aws sso login --profile your-sso-profile
   ```

3. Add `~/.local/bin` to PATH if needed. The installer creates `~/.config/dev-station/config.json` once. Enter the existing instance's account, region, ID, size, dedicated security group, OS user, timer and **verified public host key**. Get the key from a trusted console using `cut -d' ' -f1,2 /etc/ssh/ssh_host_ed25519_key.pub`. Keep each laptop's generated client ID unique. Never put private settings in this checkout.
4. Map a project name to its local Git root. Set its remote tool paths and named commands. See [the example](config.example.json). Use absolute Linux paths. The environment entries are passed literally. Keep credentials out of all entries.
5. Run `station status`, then `station run demo 'git write-tree'`. The remote tree ID must begin with the printed local snapshot ID. Run the test job. Use one connecting client at a time.

## Workstation requirements

Use an existing single-user, EBS-backed Ubuntu instance with a public IPv4 address when running, encrypted storage, OS shutdown behavior set to **stop**, EC2 Instance Connect, Git, Python 3.10+, systemd and your build tools. Use an isolated security group with no permanent SSH ingress. The laptop's role needs EC2 instance and attribute reads, interface and rule reads, start and stop, temporary group ingress grants and revocations, and EC2 Instance Connect key submission for the chosen user. Scope access to the workstation. AWS documents [Instance Connect](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-connect-methods.html) and [OS shutdown behavior](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Using_ChangingInstanceInitiatedShutdownBehavior.html).

The launcher checks the configured machine, creates a temporary key and grants port 22 only to the laptop's current public IPv4 /32. It checks the pinned host key and revokes the rule after the handshake, before sending project data. It disables SSH agent forwarding. It never copies your home directory or AWS credentials. Only run trusted projects on this machine. A remote build runs as the workstation user.

### Stop after 30 idle minutes

For a **fresh dedicated machine**, first confirm OS shutdown stops the instance. Copy `worker.py` and `install-idle.sh` through a trusted admin channel. As the workstation user run `bash install-idle.sh` with sudo available. Set the laptop timer field to `dev-station`. The timer checks once a minute. Active foreground commands hold a shared lock, even during silent work. Finishing a command resets the 30-minute clock. An open, unused connection, a separate SSH terminal or a call to `station status` does not renew it. The standard timer only monitors station work.

If the workstation already has the compatible `feedback-stop.timer` pilot service, keep it and select `feedback-stop`. This variant also observes supported processes and terminal activity. During work, the launcher updates `~/.feedback-activity` every 15 seconds. Both timers run on the server independently of the laptop or SSO session. Install only one. Shutdown may occur one polling interval after the threshold. A hung foreground job can keep the instance running. Use `station stop` once work finishes to avoid paying for the idle period. This explicitly stops the whole machine. Storage charges continue while stopped.

## Source and recovery

- Each sync builds a Git tree from a temporary index. Tracked edits and deletions are included. Stage new files with `git add` first. Check for sensitive tracked files before syncing. A filename filter is only a precaution. Ordinary untracked files, local history, remotes and Git configuration stay local. Only plain files in SHA-1 repositories are supported. No submodules, symlinks or Git LFS hydration.
- The remote copy has a Git index and a tree reference without a branch or commit history. Jobs that require Git history need a different checkout. Build outputs survive. Avoid overlapping builds and different project roots under the same name. Previous snapshot objects can remain on the volume. Check disk usage periodically.
- If a remote file was edited, sync refuses to overwrite tracked changes. Use `station run demo --remote-only 'git diff-files --name-only'` to inspect it and `station get demo path/to/file ./recovered-file` to recover a file into a new path. Reconcile the local copy first. Restore only the reviewed remote path from its saved index, or map a fresh project name for a new copy. Downloads never overwrite a local file.
- After a dropped session, check state before retrying commands with side effects. Use `station cleanup` after an interrupted connection to revoke leftover port 22 rules belonging to this client. If login expires, renew with `aws sso login --profile your-sso-profile`. Investigate any host key change from the trusted console.
- Stopping preserves EBS. Terminating may delete it. Keep source and important reports backed up separately. Recover on a replacement instance by verifying its identity, provisioning tools and the timer, updating the private profile and syncing from the laptop.

Run `py -3 -B -m unittest -v` here for offline client tests. Linux also exercises the timer boundary, silent-job lock and remote edit protection.
