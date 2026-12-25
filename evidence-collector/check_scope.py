"""Where each check gets its list of items from, and what is missing from that list.

"120 of 120 users have MFA" says little if the system has 135 users. So each result also says how many items
the check looked at (`looked_at` in the register), and this table says where the list comes from and what it leaves out.
"""

SCOPE = {
    "A.8.32": ("every commit on the first-parent line of main, from GitHub", "changes made directly on a system, and other repositories"),
    "A.8.29": ("the runs of one workflow on main, from GitHub", "other workflows, and tests that nobody wrote"),
    "A.8.4": ("the owner's access review of one repository", "installed GitHub Apps and personal access tokens"),
    "A.8.12": ("the repositories in the settings", "repositories and files that nobody added to the settings"),
    "A.8.20": ("every listening TCP socket, from ss", "UDP services, and firewalls outside this system"),
    "A.8.24": ("every endpoint that Tailscale serves", "TLS of other services, and encryption of stored data"),
    "A.8.9": ("the systemd unit folder of this system", "changed settings files, cron jobs and containers"),
    "A.8.16": ("the sync client in the settings", "every other service"),
    "A.8.13": ("the backup job in the settings", "data that the job leaves out"),
    "A.8.2": ("the root access review of this system", "what the approved scripts do, and other systems"),
    "A.8.18": ("the sudo rights in the root access review", "programs that need no sudo"),
    "A.8.19": ("the software review of this system", "software in containers and home folders"),
    "A.8.15": ("the system journal and the log in the settings", "events that a program doesn't log"),
    "A.8.5": ("the login settings of sshd", "logins of web services and at the console"),
    "A.8.8": ("pending updates from apt and global packages from npm", "containers, and software installed by hand"),
    "A.8.17": ("the clock of this system, from timedatectl", "every other system"),
    "A.8.6": ("every mounted disk file system, from the kernel", "network drives and quotas"),
    "A.8.7": ("packaged files from dpkg and set-ID files from find", "other files, and programs that run only in memory"),
    "A.5.28": ("the index of the stored registers", "a folder that somebody rebuilt together with its index"),
    "A.5.33": ("the index of the stored registers", "records from before the first line, and other records"),
    "A.5.7": ("every installed package, from dpkg", "npm packages, containers, and software installed by hand"),
    "A.5.30": ("the stamp of the last restore drill", "the recovery of a whole system"),
    "A.8.21": ("every endpoint that Tailscale serves", "DNS, the VPN itself, and services that something else offers"),
    "A.5.36": ("the other checks of this run", "policies without a check"),
}
