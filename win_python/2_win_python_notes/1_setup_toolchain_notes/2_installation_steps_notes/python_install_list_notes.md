## Noteworthy Observations: Python installation methods on Windows

There are two primary installation approaches available through WinGet: the **Classic Python Installer** and the **Python Install Manager.**

Both install official Python runtimes, but they differ in how Python installations are managed.

### Option 1: Classic Python installer
```powershell
winget install --id Python.Python.3.14 -e --override "InstallAllUsers=0 PrependPath=1 Include_launcher=1"
```

**How it works:**
Installs a specific Python version directly onto WIndows using the traditional Python installer.

The installation can be customized using installer options, including whether Python is added to PATH, whether it is installed for all users, and whether the legacy Python launcher is included.

**When this options makes the most sense:**
- **Single-version environments:** You only need one Python version and don't anticipate switching versions frequently.
- **Legacy compatibility:** You're maintaining existing Windows environments, scripts, or deployment processes that depend on the traditional installer.
- **Controlled installations:** You need explicit control over installation directories, PATH configuration, user permissions, or other installer settings.
- **Automated provisioning:** You're reproducing an established installation process that relies on classic installer options.

**Advantages:**
- Straightforward installation of a specific Python version
- Fine-grained control over installation configuration
- Compatible with established WIndows setup procedures

**Disadvantages:**
- Managing multiple Python versions can require additional configuration
- PATH and launcher behavior can become confusing when multiple installations coexist.
- Updating or removing versions may involve managing separate installations

### Option 2: Python Install Manager
```powershell
winget install --id Python.PythonInstallManager -e
```

Then install a Python runtime:
```powershell
py install 3.14
```

**How it works:**
Installs a dedicated tool for downloading, installing, and managing Python runtimes.

Rather than manually installing each Python version through a separate installer, 
Python versions can be managed through a centralized command-line interface.

**When this option makes the most sense:**
- **Multi-version development:** You work across projects requiring different Python versions
- **Active development environments:** You regularly install, upgrade, or switch between Python versions
- **Learning and experimentation:** You want to explore different Python releases without repeatedly running standalone installers
- **Long-term workstation management:** You want a consistent interface for managing Python installations.
- **Modern Python workflows:** You're setting up a new WIndows development environment and don't have legacy installation requirements

**Advantages:**
- Centralized management of Python runtimes
- Easier installation and removal of multiple versions
- Convenient command-line version selection
- Aligns with Python's newer recommended Windows installation workflow

**Disadvantages:**
- Introduces an additional management tool
- Some older scripts and workflows may expect traditional installer behavior 
- Can overlap with third-party Python version managers such as `uv`, `pyenv`, or `Conda`

**Comparison**
**Consideration** | **Classic Installer** | **Install Manager**
-|-|-
Install a specific version | Yes | Yes
Manage multiple versions | Manually or with additional tooling | Built in
Installation customization | Extensive installer options | Manager-based configuration
Legacy workflow compatibility | Strong | May require adjustments
Frequent version switching | Less convenient | More convenient 
New Windows development setup | Valid | Generally preferred

> **Important Distinction: Python Installations vs. Virtual Environments**  
Managing Python installations is not the same as managing project dependencies.  
**Python version management** determines which Python interpreter is avialable.
**Virtual environment management**  isolates project-specific Python packages and dependencies

For example, two projects might both use Python 3.14 but require different versions of FastAPI.

They can share the same installed Python runtime while using separate virtual environments.

Tools such as `uv` can manage Python installations, virtual environments, and dependencies, potentially replacing the need for a separate Python version manager.

**Decision Summary:**
- Choose the **Classic Installer** when I need a specific explicitly configured Python installation, particularly for compatibility with established Windows environments.
- Choose the **Python Install Manager** when you want a convenient, centralized way to install and manage Python versions on a modern Windows development workstation.

Neither method is inherently *better* for running Python code. The primary difference is how Python installations are provisioned and maintained.

### Global vs. Virtual Env

One additional point worth remembering: **Installing Python globally does not mean installing all your project dependencies globally.**
Regardless of which route I choose, I'll generally want isolated virutal environments for individual projects.

For my Windows learning environment, Route 2 is the sensible choice, although once I explore `uv` more, I'll be able to decide whether maintaining both tools is worthwhile.

