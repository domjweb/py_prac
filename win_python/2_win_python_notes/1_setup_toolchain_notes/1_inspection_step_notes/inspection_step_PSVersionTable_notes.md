# Noteworthy Observations: PSVersionTable

## **1. The Inspection Step**

In a new environment **always look before you change anything.**
```powershell
$PSVersionTable.PSVersion
winget --version
Get-Command python, py, uv, git, -ErrorAction SilentlyContinue | Select-Object Name, Source
```

## **Breakdown of this inspection step**
### **$PSVersionTable.PSVersion**
#### **$PSVersionTable: is an automatic variable provided by PowerShell that contains information about the PowerShell environment I'm running.**

When I execute:
```powershell
$PSVersionTable
```

I will see a hashtable that resembles this:

Name (Key) | Value |
-----|-------|
PSVersion | 7.5.4 |
PSEdition | Core
GitCommitId | 7.5.4
OS | Microsoft Windows
Platform | Win32NT
PSCompatibleVersions | {...}
PSRemotingProtocolVersion | 2.3
SerializationVersion | 1.1.0.1
WSManStackVersion | 3.0

> A hashtable is an in-memory data structure that stores key-value pairs.

#### **.PSVersion**

When I execute
```PowerShell
$PSVersionTable.PSVersion
```

My own definition: This gives me the value associated with the key `PSVersion` which would in the above case be 7.5.4
Claude's definition: I'm accessing the value associated with he `PSVersion` key. 

> An interesting detail about Powershell dot notation:  
PowerShell lets you use dot notation to access hashtable keys.  
I can also write:  
```powerhsell
$PSVersionTable["PSVersion"]
```
Both retrieve the same value.

And here's another interesting detail:
```powershell
$PSVersionTable.PSVersion.Major
$PSVersionTable.PSVersion.Minor
$PSVersionTable.PSVersion.Patch
```

That's because `PSVersion` isn't simply a string. It's a **version object** with its own properties.

For example, if your PowerShell version is `7.5.4`, these properties return `7`, `5`, and `4`, respectively.

### Verification that PSVersionTable is a Hashtable and PSVersion is "SemanticVersion"
#### A `SemanticVersion` object is a PowerShell object that represents a software version using a structured format rather than treating the version number as ordinary text.

Although the version looks like a simple number, PowerShell stores it as an object containing properties and methods.

For example:
```powershell
$Version = $PSVersionTable.PSVersion

$version.Major # 7
$version.Minor # 5
$version.Patch # 4
```

Instead of manually splitting the string `"7.5.4"` into individual numbers, you can access each component directly.

For example, this is similar to using a Python object with attributes:
```python
class SemanticVersion:
    def __init__(self, major, minor, patch):
        self.major = major
        self.minor = minor
        self.patch = patch

version = SemanticVersion(7, 5, 4)

print(version.major) # 7
```
The actual PowerShell implementation is a .NET type, but the underlying object-oriented concept is similar. 


### Why is this useful?

Imagine I'm writing a PowerShell script that requires PowerShell 7 or newer.

I could write:
```powershell
if ($PSVersionTable.PSVersion.Major -ge 7) {
    Write-Host "Compatible PowerShell version"
} else {
    Write-Host "PowerShell 7 or newer required"
}
```
> Here, `ge` means **greater than or equal to**

I can also compare complete version objects:
```poweshell
$required = [version]"7.4.0"

if ($PSVersionTable.PSVersion -ge $required) {
    Write-Host "Version requirement satisfied"
}
```

This is more reliable than comparing version strings alphabetically, where `"7.10"` could incorrectly be considered older than `"7.9"`

### Exploring the object myself

```powershell
$PSVersionTable.PSVersion | Get-Member
```

`Get-Member` is a particularly useful PowerShell command. It reveals the properties and methods available on an object. 

When I use this command I see:
Member | Purpose
-|-
`Major` | Major version number
`Minor` | Minor version number
`Patch` | Patch version number
`PreReleaseLabel` | Prerelease identifier, if present
`ToString()` | Converts the version to a string
`CompareTo()` | Compares versions

> ## One nuance: Windows PowerShell 5.1 uses `System.Version` rather than PowerShell's `SemanticVersion` type for `$PSVersionTable.PSVersion`  
The difference comes down to **Powershell's history and how its versioning system evolved.**

Windows PowerShell 5.1 and PowerShell 7 use different version objects because Microsoft introduced a more flexible versioning system as PowerShell evolved.  

### What is `System.Version`?
`System.Version` is a class built into .NET, **the software platform PowerShell is built on.**

It represents software versions using up to four numeric components:
Segments | Version #
-|-
Major | 5
Minor | 1
Build | 19041
Revision | 1234

For example, in Windows PowerShell 5.1:
```powershell
$PSVersionTable.PSVersion.GetType().FullName
```
Returns:
```powershell
System.Version
```
`System.Version` provides properties such as:
```powershell
$version.Major
$version.Minor
$version.Build
$version.Revision
```
> Notice that it uses `Build` and `Revision`, rather than the `Patch` property associated with Semantic Versioning

### Why did PowerShell introduce `SemanticVersion`?

Powershell originally ran on the Windows-focused .NET framework.

When Microsoft developed the cross-platform Powershell 6 (PowerShell Core), it adopted Semantic Versioning to better support modern software release conventions.

A semantic version can include prerelease identifiers, such as:
```
7.5.0-preview.1
7.5.0-rc.1
7.5.0
```
The traditional `System.Version` class cannot directly represent those prerelease identifiers.

So PowerShell introduced its own class:
```powershell
System.Management.Automation.SemanticVersion
```
This allows PowerShell to represent prerelease versions and expose properties such as `Patch` and `PreReleaseLabel`

### Comparing the two
Feature | `System.Version` | `SemanticVersion`
-|-|-
Origin | .NET | PowerShell
Used by | Windows PowerShell 5.1 | PowerShell 6+
Major / Minor | Yes | Yes
Build / Revision | Yes | Not in the same form
Patch | No dedicated property | Yes
Prerelase labels | No | Yes
Version comparisons | Yes | Yes

Importantly, `System.Version **isn't obsolete**. It's still widely used in .NET applications. These two classes serve somewhat different purposes

### I can create both objects myself
Even in PowerShell 7, I can create a `System.Version` object.
```powershell
$oldStyle = [System.Version]::new(7, 5, 4)
$oldStyle.GetType().FullName
```
And a PowerShell semantic version object:
```powershell
$newStyle = [System.Management.Automation.SemanticVersion]::new(7, 5, 4)
$newStyle.GetType().FullName
```
This is another useful piece of PowerShell syntax:
- `[System.Version] refers to a .NET type.
- `::` accesses a static memeber of that type.
- `new(7, 5, 4)` invokes a constructor to create an object.
> This is conceptually similar to instantiating a class in Python or C#

### One distinction to understand
`System.Version` and `SemanticVersion` are classes, while the values stored in `$PSVersionTable.PSVersion` are instances of those classes.

In other words:
```
.NET / PowerShell
    |
    +-- System.Version (class)
    |   |
    |   |
    |   +-- Version object (5.1.x.x)
    |   
    +-- SemanticVersion (class)
        |
        +-- Version object (7.5.4)
```
> This leads to a useful connection with my broader programming studies:  
PowerShell isn't just a terminal that executes commands. It's an environment where I'm constantly interacting with .NET objects.
Learning to inspect their types, properties, and methods will make PowerShell much easier to understand.  
    










