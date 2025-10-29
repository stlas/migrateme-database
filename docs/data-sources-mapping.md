# Datenquellen-Mapping für Community-Datenbank

## Übersicht

Dieses Dokument zeigt, welche Felder aus welchen Online-Quellen automatisch importiert werden können.

## Datenquellen im Überblick

| Quelle | Programme | API | Kategorien | Download-IDs | Metadaten |
|--------|-----------|-----|------------|--------------|-----------|
| **Winget** | ~10,000 | ✅ GitHub Manifests | ❌ Tags only | ✅ Windows | ✅ Gut |
| **Flathub** | ~2,500 | ✅ REST API v2 | ✅ Ja | ✅ Linux | ✅ Sehr gut |
| **Chocolatey** | ~9,000 | ✅ OData API | ❌ Tags only | ✅ Windows | ⚠️ Mittel |
| **Repology** | 300,000+ | ✅ REST API | ❌ Nein | ✅ Cross-Platform | ⚠️ Basis |

## Detailliertes Feld-Mapping

### 🟢 Winget (Windows Package Manager)

**API-Zugriff**: GitHub Repository mit YAML-Manifests
**Repo**: https://github.com/microsoft/winget-pkgs

#### Automatisch importierbar:

```yaml
# Von Winget Manifest → Unser Schema

name: ← PackageName (oder DisplayName)
category: ← Tags (MANUELL MAPPEN - keine echten Kategorien!)

identifiers:
  winget_id: ← PackageIdentifier (z.B. "Mozilla.Firefox")

metadata:
  publisher: ← Publisher
  homepage: ← PackageUrl
  license: ← License (SPDX Format)
  description: ← Description / ShortDescription

platforms:
  windows:
    available: true
    native: true

    downloads:
      - type: "winget"
        id: ← PackageIdentifier
        command: "winget install {PackageIdentifier}"
```

#### Beispiel Winget Manifest:
```yaml
PackageIdentifier: Mozilla.Firefox
PackageVersion: 119.0
PackageName: Mozilla Firefox
Publisher: Mozilla
License: MPL-2.0
ShortDescription: Fast, Private & Safe Web Browser
PackageUrl: https://www.mozilla.org/firefox/
Tags:
  - Browser
  - Mozilla
  - Web
Installers:
  - Architecture: x64
    InstallerUrl: https://...
```

#### Tag → Kategorie Mapping (manuell):
```python
TAG_TO_CATEGORY = {
    "Browser": "Browser",
    "Development": "Entwicklung",
    "IDE": "Entwicklung",
    "Editor": "Entwicklung",
    "Media": "Multimedia",
    "Video": "Multimedia",
    "Audio": "Multimedia",
    "Game": "Spiele",
    "Productivity": "Produktivität",
    "Communication": "Kommunikation",
    "Utility": "Dienstprogramme",
    # ... mehr mappings
}
```

---

### 🟢 Flathub (Linux Flatpak Repository)

**API-Zugriff**: REST API v2
**Basis-URL**: https://flathub.org/api/v2/

#### Automatisch importierbar:

```yaml
# Von Flathub API → Unser Schema

name: ← name
category: ← categories[0] (DIREKT VERWENDBAR!)

identifiers:
  flatpak_id: ← id (z.B. "org.mozilla.firefox")

metadata:
  publisher: ← developer_name
  homepage: ← urls.homepage
  description: ← summary (kurz) oder description (lang)
  icon_url: ← icon
  keywords: ← keywords (Array)

platforms:
  linux:
    available: true
    native: true
    file_types: ← mimetypes (Array)

    downloads:
      - type: "flatpak"
        id: ← id
        command: "flatpak install flathub {id}"
        recommended: true
```

#### Beispiel Flathub API Response:
```json
{
  "id": "org.mozilla.firefox",
  "name": "Firefox",
  "summary": "Fast, Private & Safe Web Browser",
  "description": "Mozilla Firefox is a free and open source web browser...",
  "developer_name": "Mozilla",
  "categories": ["Network", "WebBrowser"],
  "urls": {
    "homepage": "https://www.mozilla.org/firefox/"
  },
  "icon": "https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.mozilla.firefox.png",
  "keywords": ["web", "browser", "internet"],
  "mimetypes": ["text/html", "text/xml"]
}
```

#### Flathub Kategorien (PERFEKT!):
Flathub verwendet FreeDesktop.org Standard-Kategorien:
- AudioVideo, Audio, Video
- Development
- Education
- Game
- Graphics
- Network
- Office
- Science
- Settings
- System
- Utility

**→ Diese können wir direkt ins Deutsche übersetzen!**

```python
FLATHUB_CATEGORY_DE = {
    "Network": "Netzwerk",
    "WebBrowser": "Browser",
    "Development": "Entwicklung",
    "AudioVideo": "Multimedia",
    "Graphics": "Grafik",
    "Office": "Büro",
    "Game": "Spiele",
    "Education": "Bildung",
    "Science": "Wissenschaft",
    "Utility": "Dienstprogramme",
    # ... siehe vollständige Liste in FreeDesktop.org Spec
}
```

---

### 🟡 Chocolatey (Windows Package Manager)

**API-Zugriff**: OData API
**Basis-URL**: https://community.chocolatey.org/api/v2/

#### Automatisch importierbar:

```yaml
# Von Chocolatey API → Unser Schema

name: ← Title
category: ← Tags (MANUELL MAPPEN - wie Winget)

identifiers:
  chocolatey_id: ← Id (z.B. "firefox")

metadata:
  publisher: ← Authors
  homepage: ← ProjectUrl
  license: ← LicenseUrl (URL, kein SPDX!)
  description: ← Description
  icon_url: ← IconUrl

platforms:
  windows:
    downloads:
      - type: "chocolatey"
        id: ← Id
        command: "choco install {Id}"
```

#### Beispiel Chocolatey API Response:
```json
{
  "Id": "firefox",
  "Title": "Mozilla Firefox",
  "Authors": "Mozilla",
  "Description": "Mozilla Firefox is a fast, full-featured web browser...",
  "ProjectUrl": "https://www.mozilla.org/firefox/",
  "Tags": "browser firefox mozilla",
  "IconUrl": "https://cdn.jsdelivr.net/gh/chocolatey-community/chocolatey-coreteampackages@master/icons/firefox.svg"
}
```

**⚠️ Problem**: Tags sind Freitext, keine strukturierten Kategorien
**Lösung**: Gleiche Tag→Kategorie Mapping wie Winget

---

### 🟡 Repology (Multi-Platform Package Index)

**API-Zugriff**: REST API
**Basis-URL**: https://repology.org/api/v1/

#### Automatisch importierbar:

```yaml
# Von Repology API → Unser Schema

name: ← project (Projekt-Name)
category: ← ❌ NICHT VERFÜGBAR (manuell oder aus anderen Quellen)

identifiers:
  # Cross-Platform Package Namen
  flatpak_id: ← srcname wenn repo="flathub"
  snap_id: ← srcname wenn repo="snapcraft"
  # apt/dnf/pacman package names...

platforms:
  linux:
    downloads:
      # Automatisch aus allen gefundenen Repos generieren
      - type: "apt"
        package: ← srcname (für Debian/Ubuntu repos)
      - type: "dnf"
        package: ← srcname (für Fedora repos)
      - type: "pacman"
        package: ← srcname (für Arch repos)
```

#### Beispiel Repology API Response:
```json
{
  "firefox": [
    {
      "repo": "debian_stable",
      "srcname": "firefox-esr",
      "binname": "firefox-esr",
      "version": "115.4.0"
    },
    {
      "repo": "arch",
      "srcname": "firefox",
      "version": "119.0"
    },
    {
      "repo": "flathub",
      "srcname": "org.mozilla.firefox",
      "version": "119.0"
    }
  ]
}
```

**Vorteil**: Findet Cross-Platform Package-Namen automatisch
**Nachteil**: Keine Kategorien, keine Metadaten

---

## Import-Strategie

### Phase 1: Basis-Import (Bronze-Level)

**Priorität**: Quantität > Qualität
**Ziel**: Möglichst viele Programme mit minimal-Daten

```python
# 1. Winget Import
for manifest in winget_manifests:
    program = {
        'name': manifest['PackageName'],
        'category': map_tags_to_category(manifest['Tags']),  # Beste Schätzung
        'identifiers': {'winget_id': manifest['PackageIdentifier']},
        'platforms': {
            'windows': {
                'available': True,
                'downloads': [{'type': 'winget', 'id': ...}]
            }
        }
    }

# 2. Flathub Import
for app in flathub_apps:
    program = {
        'name': app['name'],
        'category': translate_category(app['categories'][0]),  # PERFEKT!
        'identifiers': {'flatpak_id': app['id']},
        'platforms': {
            'linux': {
                'available': True,
                'downloads': [{'type': 'flatpak', 'id': ...}]
            }
        }
    }
```

**Ergebnis**: ~12,000 Programme mit Basis-Daten

---

### Phase 2: Anreicherung (Silber-Level)

**Priorität**: Metadaten hinzufügen
**Ziel**: Programme mit vollständigen Metadaten

```python
# 3. Cross-Reference zwischen Quellen
for program in database:
    # Suche gleiches Programm in anderen Quellen
    winget_data = find_in_winget(program['name'])
    flathub_data = find_in_flathub(program['name'])
    choco_data = find_in_chocolatey(program['name'])

    # Merge Metadaten
    program['metadata'] = merge_metadata([
        winget_data, flathub_data, choco_data
    ])

    # Repology für Cross-Platform Package Namen
    repology_data = find_in_repology(program['name'])
    program['platforms']['linux']['downloads'].extend(
        extract_linux_packages(repology_data)
    )
```

**Ergebnis**: ~12,000 Programme mit erweiterten Metadaten

---

### Phase 3: Community (Gold → Platin-Level)

**Priorität**: Qualität
**Ziel**: Top 1000 Programme mit vollständigen Daten

```python
# 4. Top-Programme identifizieren (nach Popularität)
top_programs = sort_by_popularity(database, limit=1000)

# 5. Community-Beiträge für:
# - config_paths (MANUELL)
# - important_files (MANUELL)
# - migration.hints (MANUELL)
# - migration.restore_steps (MANUELL)
# - alternatives (MANUELL)

# 6. Verifizierung durch Community
for program in top_programs:
    program['yaml_meta']['verified'] = True
    program['yaml_meta']['quality_score'] = calculate_quality(program)
```

**Ergebnis**: 1000 Programme mit Platin-Qualität (Core-DB)

---

## Kategorie-Mapping-Tabelle

### Flathub → Deutsch (DIREKT)

| Flathub (EN) | Deutsch | Beschreibung |
|--------------|---------|--------------|
| AudioVideo | Multimedia | Audio/Video-Programme |
| Audio | Audio | Reine Audio-Programme |
| Video | Video | Reine Video-Programme |
| Development | Entwicklung | IDEs, Editoren, Tools |
| Education | Bildung | Lern-Software |
| Game | Spiele | Alle Spiele |
| Graphics | Grafik | Bild/Vektorgrafik |
| Network | Netzwerk | Netzwerk-Tools |
| WebBrowser | Browser | Webbrowser |
| Email | E-Mail | E-Mail-Clients |
| Office | Büro | Office-Anwendungen |
| Science | Wissenschaft | Wissenschaftliche Tools |
| Settings | Einstellungen | System-Einstellungen |
| System | System | System-Tools |
| Utility | Dienstprogramme | Hilfsprogramme |

### Winget/Chocolatey Tags → Deutsch (HEURISTIK)

| Tag Pattern | Deutsch | Regex |
|-------------|---------|-------|
| browser, web | Browser | `/(browser|web)/i` |
| ide, editor, development | Entwicklung | `/(ide|editor|dev)/i` |
| video, multimedia, media | Multimedia | `/(video|media|multimedia)/i` |
| game, gaming | Spiele | `/(game|gaming)/i` |
| office, productivity | Produktivität | `/(office|productivity)/i` |
| communication, chat, messenger | Kommunikation | `/(chat|messenger|communication)/i` |
| utility, tool, utilities | Dienstprogramme | `/(utility|tool|utilities)/i` |
| security, antivirus, firewall | Sicherheit | `/(security|antivirus|firewall)/i` |
| backup, sync, cloud | Backup & Sync | `/(backup|sync|cloud)/i` |

---

## Qualitätssicherung

### Automatische Validierung

```python
def validate_program(program: dict) -> tuple[bool, list[str]]:
    """Validiert YAML-Eintrag nach Schema v2.0"""

    errors = []

    # PFLICHTFELDER
    if not program.get('name'):
        errors.append("Fehlendes Pflichtfeld: name")
    if not program.get('category'):
        errors.append("Fehlendes Pflichtfeld: category")

    # QUALITÄTSPRÜFUNGEN
    if 'platforms' in program:
        if 'windows' in program['platforms']:
            if not program['platforms']['windows'].get('downloads'):
                errors.append("Windows verfügbar aber keine Downloads")

        if 'linux' in program['platforms']:
            if not program['platforms']['linux'].get('downloads'):
                errors.append("Linux verfügbar aber keine Downloads")

    # KATEGORIE-VALIDIERUNG
    valid_categories = [
        "Browser", "Entwicklung", "Multimedia", "Spiele",
        "Produktivität", "Kommunikation", "Dienstprogramme",
        "Sicherheit", "Backup & Sync", "Grafik", "Büro",
        "System", "Netzwerk", "Bildung", "Wissenschaft", "Sonstiges"
    ]
    if program['category'] not in valid_categories:
        errors.append(f"Ungültige Kategorie: {program['category']}")

    return len(errors) == 0, errors
```

---

## API-Rate-Limits

| Quelle | Rate Limit | Authentifizierung |
|--------|------------|-------------------|
| Winget | ∞ (GitHub) | Optional (Token) |
| Flathub | 60/min | Nein |
| Chocolatey | 100/min | Nein |
| Repology | 5 req/sec | Nein |

**Strategie**:
- Winget: Kompletten Repo clonen (einmal)
- Flathub: Paged requests mit 1 Sekunde Pause
- Chocolatey: Paged requests
- Repology: 200ms zwischen requests

---

## Zusammenfassung

### ✅ Automatisch importierbar (API verfügbar):
- Name
- Kategorie (Flathub gut, Winget/Choco heuristisch)
- Download-IDs (alle Quellen)
- Metadaten (Publisher, Homepage, Beschreibung)
- Icon-URLs (Flathub, Chocolatey)
- Dateitypen (nur Flathub)

### ❌ Manuell erforderlich (nicht in APIs):
- config_paths
- important_files
- exclude_patterns
- migration.hints
- migration.restore_steps
- alternatives
- compatibility-Details

### 🎯 Empfohlene Strategie:
1. **Auto-Import** für alle ~12,000 Programme (Bronze/Silber)
2. **Cross-Reference** zwischen Quellen (Silber → Gold)
3. **Community** für Top 1000 Programme (Gold → Platin)
4. **GitHub Repo** für Community-Beiträge
5. **CI/CD** für automatische Validierung
