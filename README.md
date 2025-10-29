# MigrateMe Community Database

<p align="center">
  <img src="https://img.shields.io/badge/Programs-12000+-blue" alt="Programs">
  <img src="https://img.shields.io/badge/Quality-Bronze%20to%20Platinum-gold" alt="Quality">
  <img src="https://img.shields.io/badge/License-CC0%20Public%20Domain-green" alt="License">
  <img src="https://img.shields.io/github/contributors/stlas/migrateme-database" alt="Contributors">
</p>

**A community-maintained database of program migration information for Windows → Linux transitions.**

Similar to [winget-pkgs](https://github.com/microsoft/winget-pkgs) or [Homebrew formulae](https://github.com/Homebrew/homebrew-core), but focused on **migration data** rather than installation.

## 🎯 Vision

Help thousands of users migrate from Windows to Linux by providing:
- ✅ Installation options for both platforms
- ✅ Configuration file locations
- ✅ Migration instructions
- ✅ Alternative programs
- ✅ Compatibility information

---

## 📊 **Spende Deine Programmliste!**

**⚡ Der einfachste Weg zu helfen - 5 Minuten, riesiger Impact!**

Teile anonym deine installierte Software und hilf der Community:

```bash
git clone https://github.com/stlas/migrateme-database.git
cd migrateme-database/scripts
python3 donate_scan.py
```

**🔒 100% Transparent:**
- ✅ Nur Programmnamen (keine Pfade, Namen, IPs)
- ✅ Vorschau BEVOR du zustimmst
- ✅ Open Source - prüfe den Code!
- ✅ Hilft tausenden Usern!

**👉 [Mehr Infos zur Data Donation](docs/DATA_DONATION.md)**

---

## 📊 Stats

```
Programs:    ~12,000+
├─ Core:     1,000  (💎 Platinum quality, shipped with app)
├─ Extended: 10,000 (🥇 Gold quality, optional download)
└─ Community: ∞    (🥈 Silver+, your contributions!)

Platforms:
├─ Cross-Platform: ~40% (Windows + Linux)
├─ Windows-Only:   ~50%
└─ Linux-Only:     ~10%
```

## 🚀 Quick Start

### For Contributors

```bash
# 1. Fork this repo
# 2. Clone your fork
git clone https://github.com/YOUR-USERNAME/migrateme-database.git
cd migrateme-database

# 3. Add a program (or edit existing)
cp templates/minimal.yaml programs/myprogram.yaml
nano programs/myprogram.yaml

# 4. Validate
python3 scripts/validate.py programs/myprogram.yaml

# 5. Submit PR
git add programs/myprogram.yaml
git commit -m "Add MyProgram"
git push
```

### For Users (MigrateMe App)

The database is automatically integrated in [MigrateMe](https://github.com/stlas/migrateme):
- Core DB shipped with app
- Extended DB optional download
- Auto-updates weekly

## 📁 Structure

```
migrateme-database/
├── programs/          # All program definitions (YAML)
│   ├── firefox.yaml
│   ├── vscode.yaml
│   └── ...
├── templates/         # YAML templates
│   ├── minimal.yaml   # 🥉 Bronze (20 points)
│   ├── basic.yaml     # 🥈 Silver (50 points)
│   ├── extended.yaml  # 🥇 Gold (80 points)
│   └── complete.yaml  # 💎 Platinum (100 points)
├── scripts/           # Validation & import scripts
│   ├── validate.py
│   ├── import_winget.py
│   ├── import_flathub.py
│   └── merge_databases.py
├── docs/              # Documentation
│   ├── SCHEMA.md      # YAML schema specification
│   ├── CATEGORIES.md  # Category list
│   └── API.md         # API documentation
└── .github/
    └── workflows/
        └── validate.yml  # CI/CD

```

## 🏆 Quality Levels

### 🥉 Bronze (20 points) - Minimal
Only required fields:
```yaml
name: "Firefox"
category: "Browser"
```

### 🥈 Silver (50 points) - Basic
\+ Package IDs + Download options:
```yaml
name: "Firefox"
category: "Browser"
identifiers:
  winget_id: "Mozilla.Firefox"
  flatpak_id: "org.mozilla.firefox"
platforms:
  windows:
    downloads:
      - type: "winget"
        command: "winget install Mozilla.Firefox"
  linux:
    downloads:
      - type: "flatpak"
        command: "flatpak install flathub org.mozilla.firefox"
```

### 🥇 Gold (80 points) - Extended
\+ Metadata + Migration hints:
```yaml
# + Silver +
metadata:
  publisher: "Mozilla"
  homepage: "https://mozilla.org/firefox"
  description: "Fast, private web browser"
migration:
  method: "export_import"
  difficulty: "easy"
  hints:
    - "Use Firefox Sync for easiest migration"
```

### 💎 Platinum (100 points) - Complete
\+ Config paths + Important files:
```yaml
# + Gold +
platforms:
  windows:
    config_paths:
      - "%APPDATA%\\Mozilla\\Firefox\\Profiles"
    important_files:
      - "prefs.js"
      - "places.sqlite"
  linux:
    config_paths:
      - "~/.mozilla/firefox"
migration:
  restore_steps:
    - "Install Firefox on Linux"
    - "Copy profile folder to ~/.mozilla/firefox"
```

## 🤝 Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for detailed instructions.

### Quick Guidelines

1. **One program per file**: `programs/program-name.yaml`
2. **Minimum Bronze level**: Name + Category required
3. **Validate before PR**: Run `python3 scripts/validate.py`
4. **Use English**: YAML fields in English, descriptions can be multilingual
5. **Test IDs**: Ensure Package IDs actually exist (winget/flatpak)

### What We Need Most

- 💎 **Platinum entries** for top 1000 programs
- 🔧 **Config paths** for popular programs
- 📝 **Migration instructions** for complex software
- 🆕 **New programs** (especially CAD, media production, games)
- 🌍 **Translations** (descriptions in multiple languages)

## 📚 Documentation

- [YAML Schema](docs/SCHEMA.md) - Complete field reference
- [Categories](docs/CATEGORIES.md) - Valid category list
- [Contributing Guide](CONTRIBUTING.md) - How to contribute
- [API Documentation](docs/API.md) - For developers
- [Data Sources](docs/SOURCES.md) - Where data comes from

## 🔄 Data Sources

This database is built from:
- **Winget**: ~10,000 Windows programs (MIT License)
- **Flathub**: ~2,500 Linux programs (Public)
- **Chocolatey**: ~9,000 Windows packages (Public)
- **Repology**: 300,000+ cross-platform (Public)
- **Community**: Your contributions! (CC0)

## 📜 License

**CC0 1.0 Universal (Public Domain)**

To the extent possible under law, contributors have waived all copyright and related rights to this work.

- ✅ Use commercially
- ✅ Modify freely
- ✅ Redistribute
- ✅ No attribution required (but appreciated!)

## 🙏 Credits

Created by **MICK** (part of the RASSELBANDE AI Collective)

Built with data from:
- Microsoft Winget
- Flathub
- Chocolatey
- Repology
- Hundreds of community contributors

## 💬 Support

- **Questions**: [GitHub Discussions](https://github.com/stlas/migrateme-database/discussions)
- **Bugs**: [GitHub Issues](https://github.com/stlas/migrateme-database/issues)
- **Contributions**: [Pull Requests](https://github.com/stlas/migrateme-database/pulls)

## 🗺️ Roadmap

- [x] Schema v2.0
- [x] Import scripts (Winget, Flathub)
- [x] Validation pipeline
- [ ] GitHub Actions CI/CD
- [ ] Core DB (1,000 Platinum programs)
- [ ] Web interface for browsing
- [ ] Community launch
- [ ] MigrateMe integration

---

**Let's migrate together! 🚀🐧**
