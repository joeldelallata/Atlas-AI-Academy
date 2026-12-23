# Atlas AI Academy | Engineering Handbook

**Version 1.0 · Week 0: Windows Development Environment**  
Prepared for Joel de la Llata · 22 December 2026

Purpose: rebuild, verify, troubleshoot and maintain a Python-based AI engineering workstation independently. This is a living reference, not a claim that all future AI tooling has been installed.

**Working principle:** Learn → Implement → Verify → Document → Commit.

## 01 | Start here: baseline and recovery decisions

This handbook records the environment observed in Joel's terminal output and screenshots. Versions are the verified baseline, not a requirement to install older versions or a claim that these are the latest releases.

| Component | Observed baseline |
|---|---|
| Windows PowerShell | 5.1 |
| Python | 3.14.3 (64-bit installation) |
| pip | 25.3 |
| Git for Windows | 2.55.0.windows.2 |
| Git Credential Manager | 2.8.0 |
| Microsoft VS Code | 1.147.0 x64 |
| GitHub | joeldelallata / Atlas-AI-Academy |
| Branch | main |
| Python environment | .venv; activation and interpreter tested |
| First execution | hello_atlas.py passed |

**Recovery decision:** On the existing computer, inspect before changing anything. On a new computer, install the core tools, authenticate, clone the existing repository, create a fresh virtual environment and run the smoke test. Do not clone over an existing working directory. Back up uncommitted work before migration.

Repository: https://github.com/joeldelallata/Atlas-AI-Academy

Observed workspace: `C:\Users\vaned\Development\Atlas-AI-Academy`. Throughout this guide, `$HOME\Development\Atlas-AI-Academy` adapts to your Windows username.

**Status at this checkpoint:** the first program runs. The Week 0 changes and handbook are not yet confirmed committed/pushed. The permanent User PATH was corrected and a session refresh worked; verify again after a fresh Windows launch. Cursor's update error remains unresolved.

## 02 | Install the workstation from scratch

**Prerequisites:** Windows computer, internet access, access to your GitHub account, and permission to install software. For a company-managed device, follow IT policies. Use a normal user account unless a trusted installer explicitly requires elevation.

1. Python: download an appropriate supported 64-bit Windows release from https://www.python.org/downloads/windows/. For this academy, Python 3.14 was verified; check package support before choosing a version for specialized AI projects. Enable the installer/manager's command-line access option if offered. Install pip if the installation offers it.
2. Microsoft Visual Studio Code: download https://code.visualstudio.com/download and run the Windows installer. Enable its PATH option if offered.
3. Git: download https://git-scm.com/download/win and run Git for Windows. Recommended options when available: command-line PATH integration, Git Credential Manager, default HTTPS transport, and a suitable line-ending policy (Joel's original configuration had core.autocrlf=true). The exact installer screens can vary. Do not reinstall a healthy installation simply to repeat optional selections.
4. Reopen Windows PowerShell from Start after installation so it can inherit updated environment variables.

Run each command separately. Do not type the prompt itself or the language label above a code block.

```powershell
$PSVersionTable.PSVersion
python --version
python -m pip --version
git --version
git credential-manager --version
where.exe git
code --version
```

**Expected results:** Python, pip, Git, credential manager and VS Code each return a version. The exact version may differ. If Python is not found, try `py --version` and check the installer/manager's PATH settings. If Git is not found, restart the terminal and inspect PATH. If code reports Cursor instead of VS Code, see section 06.

**Optional, not required for Week 1:** Docker Desktop, Node.js/npm, Postman, Ollama, PyCharm and .NET. Install or validate them when a lesson requires them. Node.js and Ollama appeared in PATH but were not tested. Do not assume PATH presence proves functionality.

References: [Python downloads][R1], [VS Code setup][R2], [Git for Windows][R3].

## 03 | Git identity, GitHub and authentication

**Concept:** Git is local version control; GitHub hosts remote repositories. A local commit is not automatically a remote backup.

If starting over, sign in at https://github.com/ (or create an account using https://github.com/signup). Joel's existing username is `joeldelallata`, and his chosen display name is Joel de la Llata. Enable two-factor authentication and secure recovery codes separately from the repository.

In GitHub Settings → Emails, verify the address used to attribute commits. If the repository is public, consider using the GitHub-provided no-reply commit address rather than exposing a personal email in commit metadata. Copy the exact address displayed by GitHub. The original configured address is intentionally omitted from this publishable manual.

```powershell
git config --global user.name "Joel de la Llata"
git config --global user.email "YOUR_VERIFIED_OR_NOREPLY_EMAIL"
git config --global --list
```

Replace the quoted email placeholder before executing. Your Git author name need not match your GitHub username. This configuration changes future commits, not old commit history. Do not share passwords, tokens, recovery codes or private keys.

To inspect credential configuration:

```powershell
git config --show-origin --get credential.helper
git credential-manager --version
```

The existing setup returned a credential helper named manager. For HTTPS pushes to GitHub, authenticate using the browser when prompted by Git Credential Manager. If sign-in is needed in VS Code, use its Accounts menu and GitHub sign-in. CLI Git authentication and editor sign-in are related workflows but are not proof of one another. Never paste a GitHub password into a repository file.

**If the academy repository already exists:** reuse it. If creating a genuinely new repository on GitHub, choose New repository, name it Atlas-AI-Academy, use main, optionally initialize a README, and choose visibility deliberately. Public is appropriate for a sanitized portfolio; private is safer for confidential work. A README describes the project. Leave license selection to a deliberate decision before publishing reusable code.

References: [GitHub commit email][R4], [GitHub account security][R5], [Credential Manager][R6].

## 04 | Clone, open and synchronize

On a new computer or if the local clone is missing:

```powershell
New-Item -ItemType Directory -Force -Path "$HOME\Development"
Set-Location "$HOME\Development"
git clone https://github.com/joeldelallata/Atlas-AI-Academy.git
Set-Location .\Atlas-AI-Academy
```

If the folder already exists, skip cloning and navigate into it instead:

```powershell
Set-Location "$HOME\Development\Atlas-AI-Academy"
git status
git remote -v
git log -5 --oneline
git fetch origin
git status
```

Expected: origin points to the academy HTTPS URL for fetch and push; branch is main. After a successful fetch, an up-to-date message indicates the local branch matches its fetched upstream. Fetch updates remote tracking information without merging into the working files. If behind and there are no uncommitted changes, review the incoming changes and use `git pull --ff-only`. If diverged or dirty, stop and inspect; never blindly reset or force-push.

Observed initial history before the recovery changes:

```text
99e0538 Week 0: Add initial Python learning structure
b0caede Initial commit
```

Open the project in Microsoft VS Code using File → Open Folder, or use the exact CLI path if Cursor intercepts code:

```powershell
& "$env:LOCALAPPDATA\Programs\Microsoft VS Code\bin\code.cmd" .
```

This path matches Joel's per-user installation; other installations may differ. The dot means the current directory. Trust the workspace only if you know and trust its files. The Explorer should show the academy root, not a home directory or an unrelated project.

References: [GitHub cloning][R7], [Git fetch][R8], [Git status][R9].

## 05 | Project structure and Markdown files

In VS Code Explorer, right-click a directory and use New Folder for directories or New File for documents. A name ending in .md denotes a Markdown document only when it is a file; the extension alone does not prevent it being a directory.

Recommended Week 0 layout (handbook location is proposed for the upcoming commit):

```text
Atlas-AI-Academy/
  .gitignore
  README.md
  00-Setup/
    git-cheatsheet.md
    setup-notes.md
    vscode-extensions.md
    Atlas_AI_Academy_Engineering_Handbook_v1.0.md
  01-Python/
    notes.md
    exercises/.gitkeep
    lessons/lesson-01/.gitkeep
    lessons/lesson-01/hello_atlas.py
    projects/.gitkeep
  Projects/
  Resources/
  .venv/                    (local only, ignored)
```

Git does not store empty directories directly; a .gitkeep placeholder is just a conventional file that makes its directory appear in a commit. Projects and Resources may be absent after cloning if no files were tracked.

Create missing directories locally with `New-Item -ItemType Directory -Path <path>` (replace the placeholder), and missing Markdown documents with `New-Item -ItemType File -Path <path>`. Avoid overwriting existing files. Example for a fresh structure:

```powershell
New-Item -ItemType Directory -Force -Path .\00-Setup
New-Item -ItemType Directory -Force -Path .\01-Python\lessons\lesson-01
```

Inspect the documents and directories:

```powershell
Get-ChildItem -Recurse -Force -Path .\00-Setup, .\01-Python
```

**Incident AA-004: directories mistakenly named as Markdown files.** We observed four empty directories: git-cheatsheet.md, setup-notes.md, vscode-extensions.md, and notes.md. After verifying no child files existed, Joel removed each empty directory and created a file at the same path, for example:

```powershell
Get-ChildItem -Force .\00-Setup\git-cheatsheet.md
Remove-Item .\00-Setup\git-cheatsheet.md
New-Item -ItemType File .\00-Setup\git-cheatsheet.md
```

Repeat only for the other incorrect empty directories. If any contents exist or a deletion confirmation mentions children, stop and preserve them. Do not use recursive deletion for this repair. Output with d----- denotes a directory; -a---- indicated a regular file in Joel's listing. The repaired documents were verified.

## 06 | VS Code, Cursor and Windows PATH

PATH is a list of directories used to locate executable commands. A program may inherit an older environment from its parent process even after User PATH is changed. This caused the real conflict on Joel's computer.

**Incident AA-001:** `code .` opened Cursor, not Microsoft VS Code. Both applications were installed. Identify resolution and inspect the three PATH scopes:

```powershell
where.exe code
where.exe cursor
Get-Command code | Select-Object Name, Source
[Environment]::GetEnvironmentVariable("Path", "User") -split ";"
[Environment]::GetEnvironmentVariable("Path", "Machine") -split ";"
$env:Path -split ";"
```

The old order placed Cursor's resources\app\codeBin ahead of Microsoft VS Code\bin. PowerShell returned Cursor's code.cmd. Desired commands: code → Microsoft VS Code; cursor → Cursor.

**Permanent correction:** press Windows+R, enter SystemPropertiesAdvanced, choose Environment Variables. In User variables (not System variables), select Path → Edit. Move the existing Microsoft VS Code\bin entry ahead of Cursor's codeBin entry. Keep the rest unchanged. Confirm all dialogs. On Joel's machine the path was C:\Users\vaned\AppData\Local\Programs\Microsoft VS Code\bin.

**Session correction:** close all editor windows and reopen from Start. If that still shows stale PATH, the following is the equivalent of our verified temporary refresh, split into shorter commands (run before venv activation; it may omit editor-injected paths):

```powershell
$machinePath = [Environment]::GetEnvironmentVariable("Path", "Machine")
$userPath = [Environment]::GetEnvironmentVariable("Path", "User")
$env:Path = $machinePath + ";" + $userPath
Get-Command code | Select-Object Name, Source
Get-Command cursor | Select-Object Name, Source
code --version
```

Expected: code.cmd under Microsoft VS Code\bin, cursor.cmd under Cursor's app\bin, and VS Code's version (observed 1.147.0). If you refresh PATH while a virtual environment is active, reactivate it or open a fresh terminal and verify the interpreter again.

**Status:** permanent User PATH order verified; current-session command resolution verified. A fresh Windows restart verification remains pending. Do not remove unrelated PATH entries or uninstall either editor.

Reference: [Microsoft environment variables][R10].

## 07 | VS Code extensions and workspace controls

Use official Microsoft extensions for the initial learning environment. Install in the Microsoft VS Code application, not Cursor.

| Extension ID | Function / observed version |
|---|---|
| ms-python.python | Python editing and execution; 2026.14.0 |
| ms-python.vscode-pylance | Completion and analysis; 2026.4.1 |
| ms-python.debugpy | Debugging; 2026.6.0 |
| ms-python.black-formatter | Formatting; 2026.8.0 |
| ms-python.vscode-python-envs | Environment management; 1.46.0 |

```powershell
$vscode = "$env:LOCALAPPDATA\Programs\Microsoft VS Code\bin\code.cmd"
& $vscode --install-extension ms-python.python
& $vscode --install-extension ms-python.vscode-pylance
& $vscode --install-extension ms-python.debugpy
& $vscode --install-extension ms-python.black-formatter
& $vscode --install-extension ms-python.vscode-python-envs
& $vscode --list-extensions
```

On a different installation, locate VS Code's executable first (or use Extensions in the UI). Some extensions install automatically as dependencies; "already installed" is normal. The NODE DEP0169 warning appeared during installation but all five extensions were successfully installed. No repair was required.

Reload: Ctrl+Shift+P → Developer: Reload Window → Enter. Open Terminal → New Terminal for PowerShell. Ctrl+J toggles the lower panel; Ctrl+P finds files; Ctrl+S saves a file. Ctrl+Shift+P opens the Command Palette, not the terminal.

**Python interpreter selection:** after section 09, use Ctrl+Shift+P → Python: Select Interpreter → choose .venv (3.14.3), whose path is .\.venv\Scripts\python.exe. If not listed, choose the option to enter/browse an interpreter path. Do not create another environment by mistake. Verify the terminal separately because its active interpreter can differ from the editor's selection.

References: [VS Code CLI][R11], [VS Code Python][R12].

## 08 | Repository security: .gitignore

A public repository must never contain API keys, tokens, patient/client information, or confidential employer files. .gitignore excludes matching untracked items; it is not encryption, an access-control mechanism, or a way to remove a secret from history. If a secret is exposed, revoke/rotate it promptly and follow the provider's incident and history-cleanup procedures.

In the root, create .gitignore if absent (`New-Item -ItemType File -Path .gitignore`). Open it in the editor. Paste the following as file content, NOT as terminal commands, and save. This compact template preserves the tested exclusion rules.

```gitignore
# Atlas AI Academy
# Python and AI Engineering Git Configuration
# Python cache
__pycache__/
*.py[cod]
*$py.class
# Virtual environments
.venv/
venv/
env/
# Environment variables and secrets
.env
.env.*
!.env.example
secrets/
credentials.json
*.pem
*.key
# Python testing and development
.pytest_cache/
.mypy_cache/
.ruff_cache/
.coverage
htmlcov/
# Jupyter Notebook
.ipynb_checkpoints/
# Build artifacts
build/
dist/
*.egg-info/
# Logs
*.log
# Local databases
*.db
*.sqlite
*.sqlite3
# Operating system files
.DS_Store
Thumbs.db
# Local IDE configuration
.vscode/
.idea/
```

Verify safely:

```powershell
Get-Content .gitignore
git check-ignore -v .env .venv/test.txt secrets/test.json
git status --short --untracked-files=all
```

All three test paths matched their intended rules in Joel's session. Commit .gitignore; commit .env.example only with placeholders; never put real keys in it. Review staged files before every push. For a team, shared non-secret editor settings can be selectively enabled later.

Reference: [Git ignore rules][R13].

## 09 | Virtual environments and interpreter activation

A virtual environment keeps a project's Python packages separate from other projects and the global installation. It uses a base Python installation and is not a full OS sandbox. Recreate environments instead of copying them between computers. This academy currently uses Python 3.14.3; use a compatible version for later AI dependencies.

At the project root, check whether the environment already exists.

```powershell
Test-Path .venv
```

If False, create it (otherwise inspect the existing one instead):

```powershell
python -m venv .venv
Test-Path .venv\Scripts\python.exe
```

Expected True. Activate the environment for the current PowerShell process:

```powershell
.\.venv\Scripts\Activate.ps1
```

If blocked, see section 10. After activation the prompt usually begins with (.venv). Verify rather than relying solely on that prefix:

```powershell
python --version
Get-Command python | Select-Object Name, Source
python -m pip --version
python -c "import sys; print(sys.executable); print(sys.prefix != sys.base_prefix)"
```

Observed Python 3.14.3; executable under .venv\Scripts; pip 25.3 under .venv\Lib\site-packages. The optional last command should print the environment interpreter and True. Select the same interpreter in VS Code as described in section 07.

**New terminal:** activation is session-specific; VS Code may activate automatically if allowed. Verify it. Run `deactivate` to restore the previous shell setup. Never commit .venv; capture project dependencies in requirements or project metadata when third-party packages are introduced. No external Python libraries were needed for the first program.

Reference: [Python venv][R14].

## 10 | PowerShell activation restriction and safe recovery

**Incident AA-002:** PowerShell reported PSSecurityException / UnauthorizedAccess when attempting Activate.ps1. The virtual environment existed; the activation script was blocked. All five scopes were Undefined, but the effective policy was Restricted on Joel's Windows machine.

```powershell
Get-ExecutionPolicy -List
Get-ExecutionPolicy
```

On Joel's personally managed session, with no explicit Group Policy restriction, the following temporary configuration permitted the locally generated activation script:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process
.\.venv\Scripts\Activate.ps1
Get-ExecutionPolicy
python --version
Get-Command python | Select-Object Name, Source
python -m pip --version
```

Verified: RemoteSigned; (.venv); Python 3.14.3; local environment python.exe; pip 25.3 in .venv. The Process setting ends with the shell session. A new session may require the procedure again. Do not override organizational policies; if MachinePolicy/UserPolicy restricts scripts, consult IT or use the alternative below. Do not set a global Bypass or Unrestricted policy.

**Alternative: no activation and no policy change.** This is particularly useful on a managed machine:

```powershell
& .\.venv\Scripts\python.exe --version
& .\.venv\Scripts\python.exe -m pip --version
& .\.venv\Scripts\python.exe 01-Python/lessons/lesson-01/hello_atlas.py
```

Execution policy helps govern script loading; it is not a complete security boundary. Treat scripts as code: review unknown scripts rather than relaxing security indiscriminately.

**Terminal literacy:** PS C:\...> means PowerShell is already running; do not type powershell again. A >> prompt can indicate multiline input; press Enter to finish if appropriate or Ctrl+C to cancel incomplete input. Run one command at a time if confused. Do not paste source files into PowerShell.

Reference: [Microsoft execution policies][R15].

## 11 | First Python execution: acceptance test

In VS Code Explorer, open 01-Python → lessons → lesson-01. Create hello_atlas.py (New File, not New Folder). Paste the code, then Ctrl+S.

```python
# Atlas AI Academy
# Lesson 01 - Hello World
# Author: Joel de la Llata

print("Hello, Atlas!")
print("My journey to becoming an AI Architect begins today.")
```

With the repo root and active .venv in PowerShell:

```powershell
python 01-Python/lessons/lesson-01/hello_atlas.py
```

Observed successful output on 22 December 2026:

```text
Hello, Atlas!
My journey to becoming an AI Architect begins today.
```

This is a smoke test: it establishes that the file can be read and executed and that its expected output appears. It does not establish the functionality of yet-uninstalled AI libraries. A comment begins with #; print() is a built-in function; quoted text is a string. The execution sequence is source file → Python interpreter → statements → terminal output.

**Incident AA-003: Cursor update failure.** A separate Cursor update dialog reported OS error 5 (Access denied) while moving resources. Joel cancelled it and received an update failure message. The successful Python execution established that the issue did not block our smoke test. Its underlying cause is not confirmed. Deferred recovery: save work, close Cursor, restart Windows, retry its official update if desired. If it recurs, consult Cursor support. Do not disable antivirus, make broad permission changes, or elevate unrelated tools.

Reference: [Python tutorial][R16].

## 12 | Architecture: venv, containers and the AI stack

| Technology | Role |
|---|---|
| Python | Language and runtime used by our programs |
| pip | Installs and manages Python packages |
| venv | Project-specific Python package isolation |
| Anaconda | Python/data science distribution |
| Conda | Manages environments and packages, including non-Python dependencies |
| uv | Python project, package and environment tooling |
| Docker | Builds images and runs containerized workloads |
| Kubernetes | Orchestrates containerized workloads at scale |
| Terraform | Defines and provisions infrastructure as code |

Other interpreters detected by VS Code included Conda base (3.13.9), aicourse (3.11.18) and uv-managed Python (3.12.14). Their installed packages and runtime behavior have not been tested. Keep them unless there is a reason to remove them. Do not mix package managers within an environment casually.

| Isolation or feature | Python venv | Docker container |
|---|---|---|
| Independent Python dependencies | Yes | Yes, if installed in image |
| OS libraries and tools | Uses host | Can package own user-space libraries |
| Filesystem/process boundaries | Not a sandbox | Provides isolation; mounts/config matter |
| Network/resource controls | No intrinsic controls | Configurable; not automatic strict limits |
| Portability | Recreate on target machine | Image-based; platform/architecture matter |
| Kernel | Host | Shared with container host; on Windows Linux containers typically use a Linux VM/WSL |

**Architectural progression:** local source code + .venv → Git commit → GitHub → build/test pipeline → container image → deploy to cloud/runtime → monitor and govern. A venv is not equivalent to Docker. Both complement each other: use venv for local development and Docker later to reproduce application runtimes across environments.

References: [Docker containers][R17], [Conda][R18], [uv][R19], [Kubernetes][R20].

## 13 | Git workflow and final Week 0 checkpoint

Git's workflow is working files → staging area → local commit → remote push. Before publishing, inspect the files. A public repo can expose email metadata and any contents you commit.

Place this Markdown handbook in 00-Setup/ using Explorer (or download the file to your machine and copy it there). Keep the PDF editions as personal reference; you may choose whether to publish them. Do not commit private or sensitive screenshots. The previously created empty Markdown files can later contain concise cross-references to this handbook.

```powershell
git status --short --untracked-files=all
git diff
git add .gitignore 00-Setup/ 01-Python/notes.md 01-Python/lessons/lesson-01/hello_atlas.py
git diff --cached --stat
git diff --cached
```

Review all staged contents (not just names). Stop if any unexpected file or private information appears. Unstage an accidental addition with `git restore --staged <path>` (replace placeholder). When satisfied:

```powershell
git commit -m "Week 0: Verify and document development environment"
git push
git fetch origin
git status
git log -3 --oneline
```

Expected after successful push/fetch: main up to date with origin/main; working tree clean if no further changes. Visit GitHub, refresh main, and verify the handbook and hello_atlas.py appear. In the Source Control UI, U means untracked; + stages; Commit records the snapshot locally; Push publishes it. A sync button may also pull changes, so inspect status first.

**Definition of done:** core versions verified; repository cloned; GitHub fetch works; folder structure correct; ignore rules tested; five extensions installed; interpreter selected; first program passes; documentation saved; commit and remote push verified. The last two Git checks occur after this handbook is copied into the local repository.

**Unresolved/optional:** fresh-session PATH check; Cursor update; Docker/Node/Postman/Ollama validation; later AI package compatibility. These do not prevent Week 1.

## 14 | Start each study session

1. Open Microsoft VS Code and the academy folder. Open a PowerShell terminal in the root.
2. Run git status and git fetch origin. If clean and behind, inspect and fast-forward; if there are unexpected changes, preserve them and diagnose.
3. Verify the interpreter. Activate .venv if needed or use its Python directly. Check the VS Code interpreter selection.
4. Run the first program if unsure the environment works. Write and save the next lesson.
5. Review, test, document, stage, commit and push. End with git status; use deactivate if desired.

```powershell
Set-Location "$HOME\Development\Atlas-AI-Academy"
git status
Get-Command code | Select-Object Name, Source
Get-Command python | Select-Object Name, Source
& .\.venv\Scripts\python.exe 01-Python/lessons/lesson-01/hello_atlas.py
```

**Curriculum next:** Week 1 Python fundamentals: variables, data types, strings, collections, conditionals, loops, functions, exceptions, JSON and modules, culminating in an AI model configuration manager. Afterward, learn APIs, LLM integration, prompts, RAG, agents, MCP, containerization and enterprise cloud architecture. For every module, include a practical lab, architecture implications, troubleshooting and an executive perspective.

**Maintenance:** treat the Markdown edition as the source of truth for the handbook; update the version, date, commands, expected output and incident status after each verified milestone. Regenerate PDFs for major milestones; never mark a step completed without evidence. Keep real credentials and private configuration outside publishable documentation.

## 15 | Official references and glossary

Each link points to the relevant official technical resource. The verified local observations are from the academy setup transcripts; commands intended for a future rebuild have not been executed on a new Windows computer.

- [R1] Python downloads: https://www.python.org/downloads/windows/
- [R2] Microsoft VS Code installation: https://code.visualstudio.com/download
- [R3] Git for Windows: https://git-scm.com/download/win
- [R4] GitHub commit email: https://docs.github.com/en/account-and-profile/how-tos/email-preferences/setting-your-commit-email-address
- [R5] GitHub account security: https://docs.github.com/en/authentication/keeping-your-account-and-data-secure
- [R6] Git Credential Manager: https://github.com/git-ecosystem/git-credential-manager
- [R7] GitHub clone: https://docs.github.com/en/repositories/creating-and-managing-repositories/cloning-a-repository
- [R8] Git fetch: https://git-scm.com/docs/git-fetch
- [R9] Git status: https://git-scm.com/docs/git-status
- [R10] PowerShell environment variables: https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_environment_variables
- [R11] VS Code CLI: https://code.visualstudio.com/docs/configure/command-line
- [R12] VS Code Python: https://code.visualstudio.com/docs/languages/python
- [R13] Git ignore: https://git-scm.com/docs/gitignore
- [R14] Python 3.14 virtual environments: https://docs.python.org/3.14/library/venv.html
- [R15] PowerShell execution policy: https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_execution_policies
- [R16] Python tutorial: https://docs.python.org/3/tutorial/introduction.html
- [R17] Docker containers: https://docs.docker.com/get-started/docker-overview/
- [R18] Conda: https://docs.conda.io/
- [R19] uv: https://docs.astral.sh/uv/
- [R20] Kubernetes: https://kubernetes.io/docs/concepts/overview/

**Glossary:** Repository = project history and files; branch = named development history; remote = hosted repository connection; staging = selecting changes for a commit; commit = saved snapshot; push = transfer local commits to remote; fetch = retrieve remote information; PATH = executable search paths; interpreter = runtime executing Python; package = installable code; environment = interpreter plus dependencies; smoke test = small test of essential function.

[R1]: https://www.python.org/downloads/windows/
[R2]: https://code.visualstudio.com/download
[R3]: https://git-scm.com/download/win
[R4]: https://docs.github.com/en/account-and-profile/how-tos/email-preferences/setting-your-commit-email-address
[R5]: https://docs.github.com/en/authentication/keeping-your-account-and-data-secure
[R6]: https://github.com/git-ecosystem/git-credential-manager
[R7]: https://docs.github.com/en/repositories/creating-and-managing-repositories/cloning-a-repository
[R8]: https://git-scm.com/docs/git-fetch
[R9]: https://git-scm.com/docs/git-status
[R10]: https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_environment_variables
[R11]: https://code.visualstudio.com/docs/configure/command-line
[R12]: https://code.visualstudio.com/docs/languages/python
[R13]: https://git-scm.com/docs/gitignore
[R14]: https://docs.python.org/3.14/library/venv.html
[R15]: https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_execution_policies
[R16]: https://docs.python.org/3/tutorial/introduction.html
[R17]: https://docs.docker.com/get-started/docker-overview/
[R18]: https://docs.conda.io/
[R19]: https://docs.astral.sh/uv/
[R20]: https://kubernetes.io/docs/concepts/overview/
