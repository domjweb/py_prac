# Noteworhty Observation: py list

The `py list` command is a part of the **modern Python Install Manager** on Windows.

It displays the Python runtimes that the manager knows about on my machine.

**Breaking down the command**
```powershell
py list
```
- `py` - Invokes the Python Install Manager (or Python launcher, depending on my installation)
- `list` - Subcommand that lists available Python runtimes

**Example output**
Tag | Name
-|-
3.14 | Python 3.14
3.13 | Python 3.13
This tells me that Python 3.14 and Python 3.13 are available on my machine

## Related commands
Command | Purpose
-|-
`py list` | Lists available Python runtimes
`py list --online` | Lists Python versions available to install
`py install 3.14` | Installs Python 3.14
`py uninstall 3.14` | Uninstalls Python 3.134
`py -V` | Displays the version of Python selected by the launcher
`py -3.13` | Launches Python 3.13

### Important distinction
Since I'm learning environment setup, there's something worth understanding.
`py list` is not the same as `pip list`
- `py list` lists Python runtimes
- `pip list` lists Python packages installed in the environment associated with that `pip` command

Also `py list` is specific to the newer Python Install Manager. The older WIndows Python launcher uses commands such as `py --list` instead.

For my planned setup, using Python Install Manager for managing Python installations and `uv` for project environments, `py list` is a useful way to inspect which Python versions are available globally.
