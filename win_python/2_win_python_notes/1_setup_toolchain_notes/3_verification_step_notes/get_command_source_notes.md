# Noteworhty Observation: (Get-Command py).Source

This command tells me where the `py` command that PowerShell resolves is located on my machine.
In this case, `py` is associated with the Windows Python launcher or Python install manager, 
depending on my installation.

## (Get-Command py) - The Cmdlet
`Get-Command` is a built-in PowerShell cmdlet that retrieves metadata about a command

Following PowerShell's verb-noun naming convention:
`Get` - The verb, describing the action being performed
`Command` - The noun, describing what the action is being performed on

## `py` - The Argument
`py` is the argument being passed to the `Get-Command` cmdlet
```poweshell
Get-Command py
```

I'm essentially asking PowerShell to retrieve information about the `py` command.

Implicitly, I'm using the `-Name` parameter. The more explicit version would be:
```powershell
Get-Command -Name py
```
Both accomplish the same thing.

An example of the returned information would be:
CommandType | Name | Version | Source
-|-|-|-
Application | py.exe | 3.13.0 | C:\Windows\py.exe

PowerShell returns an `ApplicationInfo` object, not simply a string of text.

## `()` - The Grouping Operator

The parenthesis instruct PowerShell to evaluate the encolsed expression first.

This allows me to directly interact with the object returned by `Get-Command` without having to assign it to a variable.

## `.Source` - The Property access
```powershell
(Get-Command py).Source
```

The `.` is the memeber access operator, and `Source` is the property I'm accessing on the returned object.

Because `py` is an executable application in this example, its `Source` property contains its file path.
 
