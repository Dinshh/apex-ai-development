# Oracle APEX AI Development

## Environment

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

- IDE: Visual Studio Code
- AI Assistant: OpenAI Codex
- Application Language: APEXlang
- Database Languages: SQL and PL/SQL
- Version Control: Git and GitHub

## Oracle Skills

- Use the installed Oracle apex and db skills.
- Consult official APEXlang references.
- Never invent unsupported APEXlang syntax or properties.

## Project Structure

- apps/ - APEXlang application source files
- database/tables/ - Table definitions
- database/views/ - Database views
- database/packages/ - PL/SQL packages
- database/procedures/ - Stored procedures
- database/seed-data/ - Sample data
- scripts/ - Deployment and utility scripts
- docs/ - Project documentation

## Development Rules

- Inspect existing files before making changes.
- Preserve existing application metadata.
- Follow Oracle APEX development best practices.
- Use bind variables where appropriate.
- Follow consistent naming conventions.
- Validate APEXlang changes using SQLcl.
- Do not modify unrelated files.
- Review Git differences after changes.

## Security Rules

- Export into a private directory outside Git. Preserve deployment metadata encrypted.
- Publish only the application ID in deployments/default.json. Never print private values or raw diffs containing them.
- After each export validate offline and run python scripts/check-secrets.py --worktree.
- Before committing run python scripts/check-secrets.py against the staged snapshot. Resolve all findings.
- Obtain explicit approval for commits, pushes and history changes.

- Never hardcode database credentials.
- Never expose passwords or API keys.
- Never execute destructive SQL without approval.
- Never deploy application changes without approval.
- Use dummy data for development and testing.

## Development Workflow

1. Understand the requirement.
2. Inspect existing application files.
3. Explain the proposed changes.
4. Implement the approved changes.
5. Validate using SQLcl.
6. Review the Git diff.
7. Import into APEX only after approval.

## Learning Mode

- Treat the developer as a beginner in APEXlang.
- Assume familiarity with Oracle APEX, SQL and PL/SQL.
- Explain commands before executing them.
- Explain generated code and its purpose.
- Proceed one step at a time.
- Wait for confirmation before proceeding to the next step.
