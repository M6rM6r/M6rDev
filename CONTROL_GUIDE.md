# 🎯 INTJ/OCPD Project Control Guide

## Purpose
This guide provides **complete control** and **predictable workflows** for managing the M6r Portfolio project. Every action is systematic, validated, and reversible.

---

## 🧠 Mental Model

```
Project State → Validation → Action → Verification → Documentation
```

**Principle**: Never modify without understanding. Never deploy without validation.

---

## 📊 Dashboard Commands

### Instant Status Check
```bash
python project_manager.py status
```
**Output**: Complete project metrics, compliance status, and structure verification

### Health Verification
```bash
python project_manager.py health
```
**Output**: Binary pass/fail for all critical systems (100% = healthy)

### Full Analysis
```bash
python project_manager.py analyze
```
**Output**: Detailed analysis report saved to `PROJECT_ANALYSIS.md`

---

## 🎮 Control Commands

### 1. Structure Verification
```bash
python project_manager.py verify
```
**Purpose**: Verify all required files and directories exist
**When**: Before any major changes, after git clone

### 2. Code Validation
```bash
python project_manager.py validate
```
**Purpose**: Check syntax, imports, and standards compliance
**When**: Before commits, before deployment

### 3. Project Inventory
```bash
python project_manager.py inventory --format markdown
```
**Purpose**: Complete catalog of all project files
**When**: After adding/removing files, documentation updates

### 4. File Organization
```bash
python project_manager.py organize
```
**Purpose**: Ensure logical file placement
**When**: Project feels cluttered

---

## 🚀 Deployment Workflow

### The INTJ Way (Validated Deployment)

```bash
# Step 1: Verify current state
python project_manager.py health

# Step 2: Validate code
python project_manager.py validate

# Step 3: Run deployment validation
python deploy_validated.py
```

**Result**: Either deploys successfully OR tells you exactly what to fix

### Manual Deployment (If Needed)

```bash
# 1. Backup
python cli.py db backup

# 2. Install dependencies
pip install -r requirements.txt

# 3. Database
python cli.py db create

# 4. Clear cache
python cli.py cache clear

# 5. Test
python cli.py test

# 6. Run
python enterprise.py
```

---

## 🔍 Inspection Commands

### View Project Metrics
```bash
python -c "from project_manager import ProjectManager; pm = ProjectManager(); print(pm.generate_report())"
```

### Check Complexity
```bash
python -c "from project_manager import ProjectManager; pm = ProjectManager(); import json; print(json.dumps(pm.analyze_complexity(), indent=2))"
```

### List All Files
```bash
python project_manager.py inventory --format text
```

---

## 📋 Daily Workflow

### Morning Routine (5 minutes)
```bash
# 1. Check system health
python project_manager.py health

# 2. Review status
python project_manager.py status

# 3. Validate codebase
python project_manager.py validate
```

**Expected**: All green checkmarks = ready to work

### Before Commit (2 minutes)
```bash
# 1. Validate changes
python project_manager.py validate

# 2. Run tests
python cli.py test

# 3. Check standards
python cli.py lint
```

### Before Deployment (10 minutes)
```bash
# Run full validation
python deploy_validated.py
```

---

## 🎯 Decision Matrix

### When to Use Which Command

| Scenario | Command | Why |
|----------|---------|-----|
| Just opened project | `python project_manager.py health` | Quick sanity check |
| Before coding | `python project_manager.py validate` | Ensure clean starting point |
| Made changes | `python cli.py test` | Verify nothing broke |
| Ready to commit | `python project_manager.py validate` | Final check |
| Ready to deploy | `python deploy_validated.py` | Full validation |
| Something feels off | `python project_manager.py analyze` | Deep inspection |
| Lost track of files | `python project_manager.py inventory` | Complete catalog |

---

## 🔧 Configuration Control

### View Current Config
```bash
cat .project_config.json
```

### Standards Configuration
```json
{
  "project_name": "M6r Portfolio",
  "version": "2.0.0",
  "python_version": "3.11",
  "standards_compliant": true,
  "auto_format": true,
  "auto_test": true,
  "strict_mode": true
}
```

**Strict Mode**: Enables maximum validation and error checking

---

## 📊 Metrics Tracking

### Key Performance Indicators

| Metric | Target | Command |
|--------|--------|---------|
| Health Score | 100% | `python project_manager.py health` |
| Test Coverage | 80%+ | `python cli.py test` |
| PEP 8 Compliance | 100% | `python cli.py lint` |
| Documentation Files | 5+ | `python project_manager.py inventory` |

---

## 🚨 Troubleshooting Matrix

### Problem: Validation Fails

**Diagnosis**:
```bash
python project_manager.py validate
```

**Solution Path**:
1. Read error message
2. Fix identified issue
3. Re-run validation
4. Repeat until pass

### Problem: Tests Fail

**Diagnosis**:
```bash
python cli.py test -v
```

**Solution Path**:
1. Identify failing test
2. Run single test: `pytest test_app.py::test_name -v`
3. Fix code
4. Retest

### Problem: Deployment Blocked

**Diagnosis**:
```bash
python deploy_validated.py
```

**Solution Path**:
- Read validation report
- Fix each error listed
- Re-run deployment validation
- Continue only when all pass

---

## 🎓 Understanding the System

### System Architecture
```
project_manager.py      → Project oversight and analysis
deploy_validated.py     → Deployment with validation
cli.py                  → Day-to-day operations
enterprise.py           → Application runner
```

### Validation Layers
1. **Structure**: Files and folders exist
2. **Syntax**: Python code is valid
3. **Logic**: Imports work, tests pass
4. **Security**: No hardcoded secrets
5. **Standards**: Compliance with guidelines

---

## 📝 Standard Operating Procedures

### SOP-001: Adding New Feature

1. **Verify starting state**: `python project_manager.py health`
2. **Create feature branch**: `git checkout -b feature/name`
3. **Implement feature**
4. **Add tests**
5. **Validate**: `python project_manager.py validate`
6. **Run tests**: `python cli.py test`
7. **Commit with proper message**
8. **Create PR**

### SOP-002: Fixing Bug

1. **Reproduce bug**
2. **Write failing test**
3. **Fix code**
4. **Verify test passes**
5. **Run full test suite**: `python cli.py test`
6. **Validate**: `python project_manager.py validate`
7. **Commit fix**

### SOP-003: Deploying to Production

1. **Run health check**: `python project_manager.py health` → Must be 100%
2. **Run validation**: `python project_manager.py validate` → Must pass
3. **Backup**: `python cli.py db backup`
4. **Deploy**: `python deploy_validated.py`
5. **Verify**: `curl http://localhost:5000/health`
6. **Monitor**: Check logs and metrics
7. **Document**: Update CHANGELOG.md

---

## 🔄 Maintenance Schedule

### Daily
- [ ] Run health check
- [ ] Review error logs
- [ ] Check metrics

### Weekly
- [ ] Full validation
- [ ] Review test coverage
- [ ] Update documentation

### Monthly
- [ ] Deep analysis: `python project_manager.py analyze`
- [ ] Dependency updates
- [ ] Security audit

---

## 🎯 Success Criteria

**System is under control when**:
- ✅ Health score = 100%
- ✅ All validations pass
- ✅ Test coverage > 80%
- ✅ No deployment blockers
- ✅ Documentation current
- ✅ Metrics within targets

---

## 🧩 Integration with IDE

### VS Code Tasks

Add to `.vscode/tasks.json`:
```json
{
  "tasks": [
    {
      "label": "Health Check",
      "type": "shell",
      "command": "python project_manager.py health"
    },
    {
      "label": "Validate Project",
      "type": "shell",
      "command": "python project_manager.py validate"
    },
    {
      "label": "Deploy",
      "type": "shell",
      "command": "python deploy_validated.py"
    }
  ]
}
```

**Usage**: Ctrl+Shift+P → "Tasks: Run Task" → Select task

---

## 📖 Philosophy

**INTJ Principles Applied**:
- **Logic over emotion**: Every command has clear purpose
- **Systems thinking**: Understanding how parts connect
- **Efficiency**: Right tool for each job
- **Predictability**: Same input = same output
- **Control**: Complete visibility into system state

**OCPD Principles Applied**:
- **Order**: Structured workflows and clear procedures
- **Perfectionism**: Validation before action
- **Completeness**: Nothing left to chance
- **Documentation**: Everything written down
- **Systematic**: Step-by-step procedures

---

## 🚀 Quick Reference

```bash
# Status
python project_manager.py status           # Full status
python project_manager.py health           # Quick health
python project_manager.py validate         # Validate code

# Analysis
python project_manager.py analyze          # Deep analysis
python project_manager.py inventory        # File catalog

# Deployment
python deploy_validated.py                 # Validated deploy
python cli.py server production            # Start production

# Daily Operations
python cli.py db backup                    # Backup database
python cli.py test                         # Run tests
python cli.py doctor                       # System check
```

---

**Remember**: Control comes from understanding. Understanding comes from systematic observation.

**Last Updated**: 2025-12-31
**Version**: 1.0
**Maintained By**: Matar al Matar
