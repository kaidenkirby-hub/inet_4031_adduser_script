#!/usr/bin/python3

import os
import re
import sys

# Prompt the user to choose between dry-run mode and live mode
# Dry-run mode (Y) will only print what commands would run without actually executing them
# Live mode (N) will actually create users and set passwords
dry_run_input = input("Run in dry-run mode? (Y/N): ").upper()
dry_run = dry_run_input == 'Y'

if dry_run:
    print("\n*** DRY RUN MODE - No changes will be made ***\n")
else:
    print("\n*** LIVE MODE - Users will be created ***\n")

# Read all lines from stdin into a list
lines = sys.stdin.readlines()

def main():
    for line in lines:
        # Skip empty lines
        if not line.strip():
            continue
            
        # Check if line starts with # (comment)
        match = re.match("^#", line)
        
        # Split line into fields
        fields = line.strip().split(':')
        
        # Skip if comment or wrong number of fields
        if match or len(fields) != 5:
            if dry_run:
                print(f"Skipping: {line.strip()}")
            continue
        
        username = fields[0]
        password = fields[1]
        gecos = "%s %s,,," % (fields[3], fields[2])
        groups = fields[4].split(',')
        
        # Create user account
        print("==> Creating account for %s..." % (username))
        cmd = "/usr/sbin/adduser --disabled-password --gecos '%s' %s" % (gecos, username)
        print(cmd)
        if not dry_run:
            os.system(cmd)
        
        # Set password
        print("==> Setting the password for %s..." % (username))
        cmd = "/bin/echo -ne '%s\n%s' | /usr/bin/sudo /usr/bin/passwd %s" % (password, password, username)
        print(cmd)
        if not dry_run:
            os.system(cmd)
        
        # Add to groups
        for group in groups:
            if group != '-':
                print("==> Assigning %s to the %s group..." % (username, group))
                cmd = "/usr/sbin/adduser %s %s" % (username, group)
                print(cmd)
                if not dry_run:
                    os.system(cmd)

if __name__ == '__main__':
    main()
