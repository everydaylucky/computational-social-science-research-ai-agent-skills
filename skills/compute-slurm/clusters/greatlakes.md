# Cluster profile: Great Lakes (University of Michigan, Advanced Research Computing)

Public facts collected while using the cluster in 2026. Check them against the ARC documentation (https://documentation.arc.umich.edu/) before relying on a limit. Your Slurm account goes in project_profile.md.

- Login host is `greatlakes.arc-ts.umich.edu`. Access needs the university VPN or the campus network.
- Login nodes are `gl-loginN`. ARC kills heavy processes on them and emails a warning. All computing goes through Slurm (`sbatch`, or `salloc` for an interactive session on a compute node). On 2026-09-04 a shell loop that scanned `/nfs/turbo/*` from a login node overloaded it for about 47 minutes before ARC's sysadmin killed the process and sent a warning; this is the incident compute-slurm SKILL.md rule 1 points to as a concrete case of what "heavy" means on a login node.
- The standard partition is `standard`. Check `scontrol show partition` for GPU and large-memory partitions and their limits.
- `/home/$USER` is small and backed up, for code and configuration.
- `/scratch/<root_account>/<account>/$USER` is large and fast, not backed up, and purged after 60 days without access. Active job input and output live here. A scheduled Slurm cron job (`scrontab`) that touches files can keep a working set from being purged, within the center's rules.
- Turbo shares (`/nfs/turbo/<share>`) are persistent group storage and automount on access. Never list or scan `/nfs/turbo` itself, because thousands of shares would mount at once. Open one known share by its full path, and check group membership with `groups` or `id`.
- Data Den (`/nfs/dataden`) is archive storage.
- Regulated data (for example HIPAA data) may not be stored on Great Lakes. Armis2 is the cluster for such data.
- Large transfers use Globus (endpoint `umich#greatlakes`) or the transfer host `gl-xfer.arc-ts.umich.edu`, not the login nodes.
- Software is found with `module spider <name>` and loaded with `module load <name>`.
- Support is arc-support@umich.edu.
