# Contributing to MigrateMe Database

First off, **thank you** for considering contributing! This database exists because of contributors like you. 🙏

## 🎯 How Can I Contribute?

### 1. 📊 Spende Deine Programmliste! (Einfachste Methode)

**⚡ 5 Minuten, riesiger Impact!**

Hilf uns indem du deine installierte Software teilst - komplett anonym und sicher!

```bash
# Download & Run
git clone https://github.com/stlas/migrateme-database.git
cd migrateme-database/scripts
python3 donate_scan.py
```

**Das bringt's:**
- ✅ Wir wissen welche Programme wichtig sind
- ✅ Wir können Prioritäten setzen
- ✅ Du hilfst tausenden Usern!
- ✅ 100% anonym & transparent

**👉 [Ausführliche Anleitung](docs/DATA_DONATION.md)**

---

### 2. Add a New Program

The easiest way to contribute!

```bash
# Copy a template
cp templates/minimal.yaml programs/myprogram.yaml

# Edit with your favorite editor
nano programs/myprogram.yaml

# Validate
python3 scripts/validate.py programs/myprogram.yaml

# Submit
git add programs/myprogram.yaml
git commit -m "Add MyProgram"
git push origin main
```

### 2. Improve Existing Program

Found incomplete or outdated information?

```bash
# Edit the file
nano programs/firefox.yaml

# Validate
python3 scripts/validate.py programs/firefox.yaml

# Commit
git commit -am "Update Firefox with Linux Mint package info"
git push
```

### 3. Add Configuration Paths

Most valuable! Help upgrade programs to Gold/Platinum:

```yaml
platforms:
  windows:
    config_paths:
      - "%APPDATA%\\MyProgram\\config"
    important_files:
      - "settings.json"
      - "credentials.db"
    exclude_patterns:
      - "cache/*"
      - "*.tmp"
```

### 4. Write Migration Instructions

Share your experience:

```yaml
migration:
  method: "export_import"
  difficulty: "easy"
  hints:
    - "Export settings via File → Export"
    - "Import on Linux via File → Import"
  restore_steps:
    - "Install program on Linux"
    - "Open settings dialog"
    - "Import exported configuration"
```

## 📋 Contribution Guidelines

### File Naming

```
programs/
├── program-name.yaml          ✅ Good (lowercase, hyphens)
├── MyProgram.yaml             ❌ Bad (CamelCase)
├── program name.yaml          ❌ Bad (spaces)
└── vscode.yaml                ✅ Good (short, memorable)
```

### YAML Structure

**Required Fields (Bronze Level)**:
```yaml
name: "My Program"
category: "Development"
```

**Recommended Fields (Silver Level)**:
```yaml
name: "My Program"
category: "Development"

identifiers:
  winget_id: "Publisher.MyProgram"
  flatpak_id: "com.publisher.myprogram"

platforms:
  windows:
    available: true
    downloads:
      - type: "winget"
        command: "winget install Publisher.MyProgram"

  linux:
    available: true
    downloads:
      - type: "flatpak"
        command: "flatpak install flathub com.publisher.myprogram"
```

### Categories

Use one of these standard categories:

- `Browser` - Web browsers
- `Development` - IDEs, editors, dev tools
- `Multimedia` - Audio/video programs
- `Games` - All games
- `Productivity` - Productivity tools
- `Communication` - Chat, email, VoIP
- `Utilities` - Utility programs
- `Security` - Security tools
- `Backup & Sync` - Backup/cloud sync
- `Graphics` - Image/vector graphics
- `Office` - Office applications
- `System` - System tools
- `Network` - Network tools
- `Education` - Educational software
- `Science` - Scientific tools
- `Other` - Everything else

See [docs/CATEGORIES.md](docs/CATEGORIES.md) for details.

### Package IDs

**Always verify IDs exist!**

#### Winget
```bash
# Search
winget search "Firefox"

# Verify ID
winget show Mozilla.Firefox
```

#### Flatpak
```bash
# Search
flatpak search Firefox

# Verify ID
flatpak info org.mozilla.firefox
```

#### APT/DNF/Pacman
```bash
# Debian/Ubuntu
apt search firefox

# Fedora
dnf search firefox

# Arch
pacman -Ss firefox
```

### Validation

**Always validate before submitting!**

```bash
python3 scripts/validate.py programs/myprogram.yaml
```

Checks for:
- ✅ Valid YAML syntax
- ✅ Required fields present
- ✅ Category valid
- ✅ Package IDs exist (API check)
- ✅ URLs reachable
- ✅ Quality score correct

### Quality Scores

The validator automatically calculates quality scores:

```python
def calculate_quality_score(program):
    score = 20  # Bronze (name + category)

    if identifiers:
        score += 20

    if metadata (publisher, homepage, description):
        score += 10

    if both platforms with downloads:
        score += 20

    if migration hints:
        score += 10

    if config_paths:
        score += 10

    if important_files:
        score += 5

    if restore_steps:
        score += 5

    return score  # Max 100 (Platinum)
```

## 🔍 Testing Locally

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Validation

```bash
# Single file
python3 scripts/validate.py programs/firefox.yaml

# All files
python3 scripts/validate.py programs/*.yaml

# With verbose output
python3 scripts/validate.py programs/firefox.yaml --verbose
```

### Run Tests

```bash
# Run test suite
pytest tests/

# With coverage
pytest tests/ --cov=scripts
```

## 🚀 Pull Request Process

1. **Fork** this repository
2. **Create branch**: `git checkout -b add-myprogram`
3. **Make changes**
4. **Validate**: `python3 scripts/validate.py programs/myprogram.yaml`
5. **Commit**: `git commit -m "Add MyProgram with Platinum quality"`
6. **Push**: `git push origin add-myprogram`
7. **Open PR** on GitHub

### PR Title Format

```
Add MyProgram
Update Firefox with Linux config paths
Fix typo in VSCode metadata
Upgrade GIMP to Platinum quality
```

### PR Description Template

```markdown
## What does this PR do?

Adds MyProgram to the database with Gold-level quality.

## Checklist

- [x] YAML syntax valid
- [x] Required fields present
- [x] Category correct
- [x] Package IDs verified
- [x] Validated with validate.py
- [x] Quality score: 80 (Gold)

## Testing

Tested on:
- Windows 11 (winget install worked)
- Ubuntu 22.04 (flatpak install worked)
- Config paths verified on both platforms

## Additional Notes

This program is particularly tricky to migrate because...
```

## 🤖 Automated Checks

Every PR triggers automated checks:

```yaml
✅ YAML Syntax Validation
✅ Schema Validation
✅ Package ID Verification (API calls)
✅ URL Reachability Check
✅ Quality Score Calculation
✅ Duplicate Detection
```

PRs must pass all checks before merge.

## 🏆 Recognition

Contributors are recognized in:

- **README.md** (Top contributors list)
- **yaml_meta.contributors** field in YAMLs
- **GitHub Contributors** page
- **Annual report** (if we reach 1000+ contributors!)

## 📚 Resources

### Documentation

- [YAML Schema](docs/SCHEMA.md) - Complete field reference
- [Categories](docs/CATEGORIES.md) - Valid category list
- [Data Sources](docs/SOURCES.md) - Where to find info
- [Examples](docs/examples/) - Real-world examples

### Tools

- [Winget](https://github.com/microsoft/winget-cli) - Windows package manager
- [Flathub](https://flathub.org) - Linux Flatpak repository
- [Repology](https://repology.org) - Cross-platform package search
- [YAML Validator](https://www.yamllint.com/) - Online YAML validator

### Where to Find Information

#### Config Paths

1. **Run the program** and look for config files
   - Windows: `%APPDATA%`, `%LOCALAPPDATA%`, `%USERPROFILE%`
   - Linux: `~/.config`, `~/.local/share`, `~/`

2. **Check program documentation**
   - Official docs often list config locations

3. **Ask the community**
   - Reddit, forums, Discord servers

#### Package IDs

1. **Search package managers**:
   ```bash
   winget search "program name"
   flatpak search "program name"
   ```

2. **Check Repology**:
   https://repology.org/project/PROGRAM/versions

3. **Official websites** often list package manager commands

## 💡 Tips for Great Contributions

### Start Small

Don't try to achieve Platinum on first try!

1. **Bronze**: Just add name + category
2. **Silver**: Add package IDs + downloads
3. **Gold**: Add metadata + migration hints
4. **Platinum**: Add config paths + restore steps

You can always improve later!

### Focus on Popular Programs

Programs with most impact:

- **Top 100 most installed** (check SourceForge, GitHub stars)
- **Professional tools** (Adobe alternatives, CAD, video editing)
- **Games** (Steam, Epic Games)
- **Development tools** (IDEs, databases, containers)

### Test on Real Systems

Best contributions come from actual experience!

- ✅ "I migrated this program last week and here's what worked"
- ❌ "I googled the package name and assumed it works"

### Ask for Help

Stuck? Open a **Discussion** on GitHub!

Questions like:
- "How do I find config paths for X?"
- "Is this package ID correct?"
- "How should I categorize Y?"

## 🚫 What NOT to Contribute

- **Malware/Adware** - Obviously!
- **Pirated software** - Only legal, official versions
- **Abandoned software** - No updates in 5+ years
- **Duplicate entries** - Check existing programs first
- **Proprietary tools without Linux alternative** - Unless documenting "not possible"

## 📞 Questions?

- **GitHub Discussions**: General questions
- **GitHub Issues**: Bug reports
- **Pull Requests**: Code/data contributions

---

**Thank you for contributing to MigrateMe! 🙏🚀**

Every contribution, no matter how small, helps thousands of users migrate to Linux.
