---
name: suspicious-process-review
description: Examines an unknown process, service or startup item on the user's own Windows, Linux or macOS computer and explains whether it is normal. Use when something strange appears in Task Manager or a computer is slow or behaving oddly.
---

# Suspicious process review

Find out what a process is before anyone stops or deletes it.

## Steps

1. Ask for the exact name, operating system, what the user noticed and when it began.
2. Collect facts with commands that only read:

   Windows PowerShell:

   ```
   Get-Process -Id <PID> | Select-Object Name, Id, Path, StartTime, Company
   Get-CimInstance Win32_Process -Filter "ProcessId=<PID>" | Select-Object ParentProcessId, CommandLine
   Get-AuthenticodeSignature "<path>"
   ```

   Linux or macOS:

   ```
   ps -p <PID> -o pid,ppid,user,lstart,command
   lsof -nP -i -a -p <PID>
   ```

3. Weigh the location, signature, parent process, command line, network connections and how it starts.
4. Compare with software the user installed recently.

## Signs worth a closer look

- A system name running from a temporary or downloads folder
- A name with one letter changed
- A document program that launched a command shell
- A long encoded command

None of these is proof alone. A valid signature is not proof of safety either.

## Report

Say **expected**, **unclear** or **suspicious**, with reasons. Then give the safest next step, such as a scan with the built-in antivirus.

## Rules

- Ask users to hide passwords and tokens, which can appear in command lines.
- Do not stop, delete or upload anything without permission. Uploading a file to a scanning site may make it public.
- On a work computer, send the user to the IT team first.
