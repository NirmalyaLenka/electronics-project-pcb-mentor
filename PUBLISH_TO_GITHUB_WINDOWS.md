# Publish this project to GitHub (Windows PowerShell)

These commands target the public repository owned by `NirmalyaLenka`: <https://github.com/NirmalyaLenka/electronics-project-pcb-mentor>. They do not contain a password or token; authenticate with Git Credential Manager or GitHub CLI when Git prompts you.

## 1. Download and extract

Place `electronics-project-pcb-mentor-final.zip` in `D:\downloads of browser`. Open PowerShell and run:

```powershell
$downloadDir = 'D:\downloads of browser'
$zipPath = Join-Path $downloadDir 'electronics-project-pcb-mentor-final.zip'
$projectDir = Join-Path $downloadDir 'electronics-project-pcb-mentor'

if (-not (Test-Path -LiteralPath $zipPath)) {
    throw "ZIP not found: $zipPath"
}

# Preserve any existing extracted folder instead of silently mixing old/new files.
if (Test-Path -LiteralPath $projectDir) {
    $stamp = Get-Date -Format 'yyyyMMdd-HHmmss'
    Rename-Item -LiteralPath $projectDir -NewName "electronics-project-pcb-mentor-backup-$stamp"
}

Expand-Archive -LiteralPath $zipPath -DestinationPath $downloadDir
Set-Location -LiteralPath $projectDir
```

If you use a different ZIP filename, change `$zipPath` accordingly.

## 2. Test before publishing

```powershell
python --version
python -m pip install pytest
python -m pytest tests/ -v
python scripts/trace_calc.py --current 1.5 --temp-rise 20 --copper-oz 1 --layer external
```

Fix any local errors before proceeding. Python 3.9+ is the documented minimum.

## 3. Create the initial commit and push

The repository was checked on 28 November 2026 and had no repository contents at that time. If you have added files directly on GitHub since then, stop and clone/pull that history rather than forcing a push.

```powershell
git --version

git init -b main
# Set the author identity for this repository's commits.
git config user.name "Nirmalya Lenka"
git config user.email "carmodbhai@gmail.com"
git add .
git status --short
git commit -m "Release v1.1.0: improve electronics and PCB mentor"
git remote add origin https://github.com/NirmalyaLenka/electronics-project-pcb-mentor.git

# Safety check: if the remote already has a main branch, stop and inspect before pushing.
$remoteMain = git ls-remote --heads origin main
if ($LASTEXITCODE -ne 0) {
    throw 'Could not inspect the GitHub remote. Check network/authentication and try again.'
}
if ($remoteMain) {
    throw 'Remote main already exists. Stop; clone the repository and merge/rebase intentionally instead of pushing over existing history.'
}

git push -u origin main
```

If `origin` already exists, inspect it with `git remote -v`. If it points to the correct repository, do not run `git remote add origin` again. Git commit attribution is controlled by Git configuration, not by the `CITATION.cff` file.

## 4. Verify the result

Open <https://github.com/NirmalyaLenka/electronics-project-pcb-mentor> and check that the README, docs, scripts, tests, and workflow are present. The first workflow run can be checked under **Actions**. Do not add a green CI badge until its workflow has run successfully.
