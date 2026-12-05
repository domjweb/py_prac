# Noteworthy Observations: Get-ChildItem -Force

| Component | Description |
|-|-|
| `Get` | The verb indiccating that we're retrieving information |
| `ChildItem` | The noun representing items contained within a parent location. |
| `-Force` | A switch parameter that allows normally excluded items to be retrieved |

## Get-ChildItem
`Get-ChildItem` retrieves the items containeds within a specified location. If no location is specified, 
it defaults to your current working location

For example, imagine the following project directory:
my-project/
    .git/ (hidden)
    src/
    .env (hidden)
    README.md
    pyproject.toml
Running:
```powershell
Get-ChildItem
```

Would return
```
src
README.md
pyproject.toml
```

Whereas running:
```powershell
Get-ChildItem -Force
```

Would return:
```
.git
src
.env
README.md
pyproject.toml
```

In this esxample, I'm assuming `.git` and `.env` have the Windows Hidden attribute. 
Unlike Unix, a leading period does not automatically make a file hidden on Windows.

## What exactly is -Force?

`-Force` is a **switch parameter**. A switch parameter does not require an accompanying argument. 
Its presence enables a particular behavior.
 
It is also used by several other PowerShell cmdlets:
| Command | Effect of `-Force` |
|-|-|
| `Get-ChildItem -Force` | Includes hidden and system items. |
| `Remove-Item -Force` | Allows removal of hidden or read-only items. |
| `Copy-Item -Force` | Allows copying over certain otherwise protected items, such as read-only files |

The exact behavior of `-Force` depends on the cmdlet and provider using it.

**Important:** `-Force` does not override security permissions or grant administrator privileges.

## Common Get-ChildItem parameters
| Parameter | Purpose |
|-|-|
| `-Force` | Include hidden and system items. |
| `-Recurse` | Retrieve items within nested directories |
| `-File` | Retrieve only files |
| `-Directory` | Retrieve only directories |
| `-Name` | Return item names rather than full objects |
| `-Path` | Specify the location to inspect |
| `-Filter` | Filter items by a specified pattern |
| `-Hidden` | Retrieve only hidden items |

You can also combine parameters:
```powershell
Get-ChildItem -Force -Recurse
```
This retrieves items recursively, including hidden items.

## Powersehll vs. Unix equivalents
| Powershell | Unix/Linux |
|-|-|
| `Get-ChildItem` | `ls` |
| `Get-ChildItem -Force` | ls -a |
| `Get-ChildItem -Recurse` | la -R |
| `Get-ChildItem -Force -Recurse` | ls -aR |

One fundamental distinction worth remembering is that `Get-ChildItem` returns objects, not simply formatted text.
When working with the filesystem, these are typically `System.IO.FileInfo` and `System.IO.DirectoryInfo` objects.

That means I can directly access their properties.
```powershell
Get-ChildItem -Force | Select-Object Name, Attributes
```

This retrieves the items and displays their names and filesystem attributes, allowing me to inspect which items are actually marked as hidden.




 

