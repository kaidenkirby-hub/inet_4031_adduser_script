#!/usr/bin/python3

# INET4031
# Kaiden Kirby
# Date Created: 03/29/2026
# Date Last Modified: 03/29/2026

# Imports the os module for interacting with the operating system (running commands)
import os
# Imports the re module for regular expression pattern matching
import re
# Imports the sys module for reading input from stdin (the input file)
import sys


def main():
 # Loop through each line of input from the file redirected to stdin
    for line in sys.stdin:

        # Check if the line starts with a '#' character
        # The # is used to mark comments in the input file - lines starting with # should be skipped
        match = re.match("^#",line)

        # Split the line into fields using colon as the delimiter
        # The input file format is: username:password:lastname:firstname:groups
        fields = line.strip().split(':')

        # If the line is a comment (starts with #) OR doesn't have exactly 5 fields, skip processing
        # A valid user entry must have all 5 fields: username, password, last name, first name, groups
        # If either condition is true, this line is invalid and should be ignored
        if match or len(fields) != 5:
            continue

         # Extract the username from the first field
        username = fields[0]
        # Extract the password from the second field
        password = fields[1]
        # Create the GECOS field for the passwd file
        # Format: "Firstname Lastname,,," (the commas are placeholders for room, work phone, home phone)
        # The GECOS field stores user's full name and optional contact info
        gecos = "%s %s,,," % (fields[3],fields[2])

        
        # Split the groups field by commas to get a list of groups
        # Groups are stored as comma-separated values in the 5th field (e.g., "group01,group02")
        groups = fields[4].split(',')

         # Print status message indicating we're creating this user account
        print("==> Creating account for %s..." % (username))
          # Build the adduser command to create the user account
        # --disabled-password: creates account without setting a password initially
        # --gecos: sets the GECOS field (full name and info)
        cmd = "/usr/sbin/adduser --disabled-password --gecos '%s' %s" % (gecos,username)

          # UNCOMMENT THESE LINES WHEN READY TO ACTUALLY CREATE USERS
        # print(cmd)
        # os.system(cmd)
        
        # Print status message indicating we're setting the password
        print("==> Setting the password for %s..." % (username))
         # Build the command to set the user's password
        # echo -ne sends the password twice (once for the prompt, once for confirmation)
        # The output is piped to passwd which reads the password and sets it
        cmd = "/bin/echo -ne '%s\n%s' | /usr/bin/sudo /usr/bin/passwd %s" % (password,password,username)

         # UNCOMMENT THESE LINES WHEN READY TO ACTUALLY SET PASSWORDS
        # print(cmd)
        # os.system(cmd)
        
        # Loop through each group this user should be added to
        for group in groups:
               # Check if the group name is not '-'
            # '-' in the groups field means this user should not be added to any groups
            # So we only process if the group is something other than '-'
            if group != '-':
                print("==> Assigning %s to the %s group..." % (username,group))
                # Build the adduser command to add this user to the group
                cmd = "/usr/sbin/adduser %s %s" % (username,group)
                #print(cmd)
                #os.system(cmd)

if __name__ == '__main__':
    main()
