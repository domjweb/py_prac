# Noteworthy Observations: Get-Command, -ErrorAction, SilentlyContinue

The line in the inspection step:
```powershell
Get-Command python,k py, uv, git -ErrorAction SilentlyContinue | Select-Object Name, Source
```

This highlighted line is a **PowerShell command that checks whether four development tools are available on my computer, then displays information about the ones it finds.**

This is a great command to understand because it introduces several important PowerShell concepts: **cmdlets, parameters, pipelines, and object properties.**

## Get-Command -Find available commands

A built-in PowerShell cmdlet that discovers commands available in my current environment.

It can find things like:
- Executable programs (`.exe`)
- PowerShell cmdlets
- Functions
- Aliases
- Scripts

For example:
```powershell
Get-Command python
```

This asks PowerShell:
"Can you find a command named `python` that I can execute?"

If Python is installed and accessible through my PATH (or otherwise discoverable), PowerShell will return information about it

## `python, py, uv, git` - The commands we're searching for
```powershell
Get-Command python, py, uv, git
```
Instead of searching for one command, we're searching for four.

Command | Purpose
-|-
`python` | Runs the Python interpreter
`py` | Windows Python launcher or Python install manager command, depending on installation
`uv` | Python package and project manager
`git` | Version control tool
> **Important syntax detail:** The commas create a list of command names that gets passed to `Get-Command`  
This means I don't have to execute `Get-Command` four separate times.

## `-ErrorAction Silently Continue` - Suppress error messages
```powershell
-ErrorAction SilentlyContinue
```
This is a particularly useful PowerShell feature.

`-ErrorAction` is a **common parameter** supported by PowerShell cmdlets.

It controls how PowerShell responds to non-terminating errors.

`SilentlyContinue` tells PowerShell to suppress those error messages and continue executing.

For example, imagine I haven't installed `uv` yet.
Without the `SilentlyContinue` parameter:
```powershell
Get-Command uv
```
PowerShell might display:
```
Get-Command : The term 'uv' is not recognized...
```

With it:
```powershell
Get-Command uv -ErrorAction SilentlyContinue
```
Powershell simply produces no output if it can't find `uv`.

This is useful during environment inspection because a **missing tool is something you're checking for, not ecessarily an unexpected failure.**

## `|` - The pipeline operator

> Another exmaple of piping, a concept I'm not fully familiar with yet and should explore further

The basic idea is the same as Unix/Linux terminals:
**Take output from one command and pass it to another.**

However, PowerShell has an important distinction.
**PowerShell pipelines pass objects, not just plain text.**

For example:
1.) `Get-Command` - Finds commands and returns command-information objects
2.) Pipeline `|` passes objects
3.) `Select-Object` selects the properties I want to display
4.) Final output: Name and Source

This object oriented approach is one of the biggest conceptual differences between PowerShell and traditional Unix shells.

## Select-Object Name, Source - Choosing specific properties
`Get-Command` returns objects containing several properties

`Select-Object` creates new objects containing only the properties I specify. 

In this case:
- **Name:** The name of the discovered command.
- **Source:** Where the command comes from. For external executables, this commonly contains the executable's full filesystem path.

For example, I might see something like:
Name | Source
-|-
`python.exe` | C:\Python313\python.exe
`py.exe` | C:\Windows\py.exe
`git.exe` | C:\Program Files\Git\cmd\git.exe

Notice in this example `uv` is missing. That would indicate PowerShell didn't find it during this lookup.

Also, `Source` doesn't always mean a filesystem path. For PowerShell cmdlets, it may identify the module that provides the command.

## Putting it all together 
```powershell
Get-Command python, py, uv, git -ErrorAction SilentlyContinue | Select-Object Name, Source
```
Translated into plain English:
> Search for the commands `python, py, uv, and git`. Don't display errors for commands that aren't found.  
For the commands that are found, show only their names and sources.


