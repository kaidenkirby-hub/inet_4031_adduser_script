Program Description

This Python script automates the creation of multiple user accounts on Ubuntu Linux. Instead of manually running adduser and passwd commands for each user, the script reads user data from an input file and creates all accounts automatically. It uses the same underlying system commands that an administrator would type manually, saving time and reducing errors when setting up many accounts at once.

Program User Operation

To use this script, first make it executable with chmod a+x create-users.py. Then run it with the input file redirected to standard input: ./create-users.py < create-users.input. The script will read each line from the input file and create the corresponding user accounts.

The input file uses colon delimiters with five fields per line: username, password, last name, first name, and groups. Each user should be on its own line. To skip a line, start it with the # character. To create a user without adding them to any groups, use a dash in the groups field.

For testing, the script can be run in dry-run mode by commenting out the os.system lines and uncommenting the print lines. This will show what commands would be executed without actually modifying the system.
