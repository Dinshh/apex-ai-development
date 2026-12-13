# apex-ai-development
AI-assisted Oracle APEX development using APEXlang, Codex and SQLcl.

## Overview

A practical project demonstrating AI-assisted Oracle APEX
development using APEXlang, Codex, SQLcl and GitHub.

## Local development environment

Only the database runs in Docker. ORDS runs on Windows and connects to the published database port.

| Component | Local configuration |
| --- | --- |
| Host | Windows 11 Pro |
| Containers | Docker Desktop 4.102.0 with WSL 2 |
| Database | Oracle AI Database 26ai Free 23.26.4.0.0 |
| Container and volume | `oracle26ai` with `oracle-data` |
| Database endpoint | `localhost:1521/FREEPDB1` |
| Oracle APEX runtime | 26.2.0 |
| APEXlang metadata | 26.2.0+3479 |
| ORDS | 26.3.2, standalone on Windows |
| Java | 25.0.5.1 LTS |
| SQLcl | 26.3.2 |
| Workspace | `APEX_AI_DEV` |
| Parsing schema | `DHINDB` |
| Application | 100 - Employee Management System |
| APEX | [Local App Builder](http://localhost:8080/ords/apex) |

## Safe APEXlang workflow

1. Export to a private folder outside Git. Back up the deployment JSON encrypted before editing the export. Windows DPAPI CurrentUser backups require the original Windows profile. Recover with ProtectedData.Unprotect using CurrentUser and null optional entropy. Keep recovered files outside Git.
2. In a separate publishing copy, replace the entire contents of `deployments/default.json` with `{"app":{"id":100}}`. Review any new deployment settings privately. Exclude all other deployment files, wallets and connection settings before copying reviewed source into this project. Keep `.apex/apexlang.json`.
3. Edit in VS Code. From the repository root start `sql /nolog` and run the following at the SQLcl prompt.

   ```text
   apex validate -input "apps/employee-management-system"
   exit
   ```

4. Require the explicit validation success message. Run `python scripts/check-secrets.py --worktree` with Python 3.10+ and review changed paths with `git diff --stat`. Earlier revisions may contain private values, including removed lines in a raw diff.
5. After staging reviewed files, run `python scripts/check-secrets.py` to scan the entire Git index. Exit codes are 0 for clean, 1 for findings and 2 for errors. This manual check does not scan history or ignored untracked files. Check publication history separately before any approved push.
6. Import only with approval. Supply the protected environment configuration for existing installations when checksum continuity matters. APEX can generate an omitted salt. Changing it invalidates existing checksummed bookmarks. Test in development with dummy data.

See [Oracle APEX 26.2 deployment files](https://docs.oracle.com/en/database/oracle/apex/26.2/apxdc/understanding-apexlang-deployment-files.html).

## Objective

Learn modern AI-assisted Oracle APEX development,
source control and application deployment.
