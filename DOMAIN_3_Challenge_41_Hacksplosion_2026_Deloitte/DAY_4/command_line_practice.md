# Command-line and file-navigation practical
Run commands only in your own practice folder. Record the actual result after each command.

## PowerShell commands
```powershell
Get-Location
Get-ChildItem
New-Item -ItemType Directory -Name cli_practice
Set-Location cli_practice
New-Item -ItemType File -Name sample.txt
Set-Content sample.txt "My command-line practice"
Get-Content sample.txt
Get-ChildItem
Set-Location ..
Get-Location
```

## Evidence record
- Current directory output: `C:\Users\rpnis\OneDrive\Desktop\BIT_INIYA_OPENHIRING_WEEK1\DOMAIN_3_Challenge_41_Hacksplosion_2026_Deloitte\DAY_4` (`Get-Location`)
- Directory listing: `SCREENSHOTS` (folder), `command_line_practice.md` (869 B), `directory_inspection.py` (412 B), `PROOF_CHECKLIST.md` (749 B) (`Get-ChildItem`)
- New folder created: `cli_practice` directory created cleanly inside `DAY_4` (`New-Item -ItemType Directory -Name cli_practice`)
- File created: `sample.txt` created inside `DAY_4\cli_practice` (`New-Item -ItemType File -Name sample.txt`)
- File content displayed: `My command-line practice` (`Get-Content sample.txt`; size `26` bytes shown by `Get-ChildItem`)
- Returned to parent folder: `Set-Location ..` returned to `...\DAY_4`, confirmed by `Get-Location` and `python directory_inspection.py` (listing `cli_practice`, `command_line_practice.md`, `directory_inspection.py`, `PROOF_CHECKLIST.md`, `SCREENSHOTS` and parent `DOMAIN_3_Challenge_41_Hacksplosion_2026_Deloitte`)
- Any error and resolution: None — all PowerShell commands and `directory_inspection.py` completed with exit code `0`.


## Optional Python supporting exercise
Run `python directory_inspection.py` from this folder to display the current directory, its items, and its parent directory. This supplements (but does not replace) the required command-line practice.
