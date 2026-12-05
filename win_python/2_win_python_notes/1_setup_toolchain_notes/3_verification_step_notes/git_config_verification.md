# Noteworthy Observation: git config settings

```powershell
git config --global user.name "Your Name"
```

Component | Explanation
-|-
`git` | The executable being invoked
`config` | The Git subcommand used to read and modify configuration settings
`--global` | The flag specifying the user-level configuration scope
`user` | The configuration section
`name` | The configuration variable within the section
`"Your Name"` | The value assigned to the configuration variable

Git uses a `section.key` notation to access configuration variables

## How Git stores the configuration
When I execute these commands:
```powershell
git config --global user.name "John Doe"
git config --global user.email "john@example.com
```

Git writes the settings to a configuration file, typically `~/.gitconfig` using an INI-style format (what is INI? something to look up later)
```INI
[user]
    name = John Doe
    email = john@example.com
```

I can conceptually think of this like a nested dictionary in Python:
```python
config = {
    "user": {
        "name": "John Doe",
        "email": "john@example.com"
    }
}
```

However this is just a conceptual comparison, not how Git actually stores its configuration

## Definition for my technical notes
> The `user` section is a configuration namespace within Git that groups configuration variables associated  
with a user's identity. Git uses these variables, primarily `user.name` and `user.email`,  
to populate author and committer metadata when creating commits.

