# MigrateMe YAML Schema v2.0

## Übersicht

Das erweiterte YAML-Schema v2.0 unterstützt die Community-Datenbank mit:
- Download-Pfaden für alternative Installationsmethoden
- Konfigurationspfaden für automatisches Backup/Restore
- Wichtigen Dateien und Ausschlussmustern
- Cross-Platform Package-Manager-IDs
- Erweiterte Metadaten

## Minimal-Schema (Pflichtfelder)

Für Community-Beiträge und Auto-Import reichen diese Felder:

```yaml
name: "Firefox"
category: "Browser"
```

**Das war's!** Alles andere ist optional und kann später ergänzt werden.

## Vollständiges Schema

### Root-Level Felder

```yaml
# === PFLICHTFELDER ===
name: "Mozilla Firefox"              # Programmname (eindeutig)
category: "Browser"                   # Deutsche Kategorie

# === IDENTIFIKATOREN ===
identifiers:
  winget_id: "Mozilla.Firefox"        # Winget Package ID
  chocolatey_id: "firefox"            # Chocolatey Package ID
  flatpak_id: "org.mozilla.firefox"   # Flatpak Application ID
  snap_id: "firefox"                  # Snap Package ID
  appimage_name: "Firefox"            # AppImage Name (falls vorhanden)

# === METADATEN ===
metadata:
  publisher: "Mozilla Foundation"     # Herausgeber/Entwickler
  homepage: "https://www.mozilla.org/firefox/"
  license: "MPL-2.0"                  # SPDX License Identifier
  description: "Freier Open-Source Webbrowser mit Fokus auf Privatsphäre"
  keywords:                           # Suchbegriffe
    - "Browser"
    - "Web"
    - "Internet"
  icon_url: "https://..."             # Icon URL (optional)

# === PLATTFORM-SPEZIFISCHE INFORMATIONEN ===
platforms:

  windows:
    # Verfügbarkeit
    available: true
    native: true                      # Nativ oder Emulation/WSL

    # Konfigurationspfade (für Backup/Restore)
    config_paths:
      - "%APPDATA%\\Mozilla\\Firefox\\Profiles"
      - "%LOCALAPPDATA%\\Mozilla\\Firefox\\Profiles"

    # Wichtige Dateien (werden priorisiert gesichert)
    important_files:
      - "prefs.js"                    # Einstellungen
      - "places.sqlite"               # Lesezeichen/Historie
      - "key4.db"                     # Passwörter
      - "logins.json"                 # Gespeicherte Logins
      - "sessionstore.jsonlz4"        # Offene Tabs

    # Ausschlussmuster (nicht sichern)
    exclude_patterns:
      - "*.lock"                      # Lock-Dateien
      - "cache2/*"                    # Browser-Cache
      - "startupCache/*"              # Startup-Cache
      - "thumbnails/*"                # Vorschaubilder

    # Unterstützte Dateitypen (optional)
    file_types:
      - ".html"
      - ".htm"
      - ".mhtml"

    # Download-Optionen
    downloads:
      - type: "winget"
        id: "Mozilla.Firefox"
        command: "winget install Mozilla.Firefox"
        recommended: true

      - type: "chocolatey"
        id: "firefox"
        command: "choco install firefox"

      - type: "installer"
        url: "https://www.mozilla.org/firefox/download/"
        notes: "Offizieller Download von mozilla.org"

  linux:
    # Verfügbarkeit
    available: true
    native: true

    # Konfigurationspfade
    config_paths:
      - "~/.mozilla/firefox"
      - "~/.cache/mozilla/firefox"

    # Wichtige Dateien (gleiche wie Windows)
    important_files:
      - "prefs.js"
      - "places.sqlite"
      - "key4.db"
      - "logins.json"
      - "sessionstore.jsonlz4"

    # Ausschlussmuster
    exclude_patterns:
      - "*.lock"
      - "*/cache2/*"
      - "*/startupCache/*"
      - "*/thumbnails/*"

    # Unterstützte Dateitypen
    file_types:
      - ".html"
      - ".htm"
      - ".mhtml"

    # Download-Optionen (mehrere Methoden möglich!)
    downloads:
      - type: "flatpak"
        id: "org.mozilla.firefox"
        command: "flatpak install flathub org.mozilla.firefox"
        recommended: true
        notes: "Sandboxed, automatische Updates"

      - type: "snap"
        id: "firefox"
        command: "sudo snap install firefox"

      - type: "apt"
        distros: ["debian", "ubuntu", "mint"]
        package: "firefox-esr"
        command: "sudo apt install firefox-esr"

      - type: "dnf"
        distros: ["fedora", "rhel", "centos"]
        package: "firefox"
        command: "sudo dnf install firefox"

      - type: "pacman"
        distros: ["arch", "manjaro"]
        package: "firefox"
        command: "sudo pacman -S firefox"

      - type: "website"
        url: "https://www.mozilla.org/firefox/download/"
        notes: "Offizieller Download"

# === MIGRATIONS-INFORMATIONEN ===
migration:
  difficulty: "easy"                  # easy, medium, hard
  method: "export_import"             # direct_copy, export_import, cloud_sync, manual_configuration, not_possible

  # Automatisch generierte Hinweise (basierend auf method)
  hints:
    - "Firefox-Profil kann direkt kopiert werden"
    - "Sync-Account empfohlen für einfache Übertragung"

  restore_steps:
    - "Firefox auf Linux installieren"
    - "Profil-Ordner von Windows nach ~/.mozilla/firefox kopieren"
    - "Firefox starten und Profil auswählen"

  # Datenquellen für Migration
  data_sources:
    - type: "profile"
      windows_path: "%APPDATA%\\Mozilla\\Firefox\\Profiles"
      linux_path: "~/.mozilla/firefox"
      copy_method: "direct"           # direct, export_import, sync

    - type: "sync"
      service: "Firefox Sync"
      requires_account: true
      notes: "Einfachste Methode für Lesezeichen, Passwörter, Add-ons"

# === ALTERNATIVE PROGRAMME ===
alternatives:
  linux:
    - name: "LibreWolf"
      reason: "Privacy-fokussierte Firefox-Alternative"
      flatpak_id: "io.gitlab.librewolf-community"

    - name: "Firefox ESR"
      reason: "Extended Support Release für Stabilität"
      package: "firefox-esr"

# === KOMPATIBILITÄTS-INFORMATIONEN ===
compatibility:
  data_format_compatible: true        # Können Daten direkt übertragen werden?
  settings_compatible: true           # Sind Einstellungen kompatibel?
  plugins_compatible: true            # Funktionieren Plugins/Extensions?
  notes: "Firefox ist plattformübergreifend identisch"

# === NOTIZEN ===
notes: |
  Firefox ist eines der am besten migrierbaren Programme.
  Profil kann direkt kopiert werden, oder Firefox Sync nutzen.
  Extensions funktionieren plattformübergreifend identisch.

# === METADATEN DES YAML-EINTRAGS ===
yaml_meta:
  version: "2.0"                      # Schema-Version
  last_updated: "2025-10-29"          # Letztes Update
  contributors:                       # Community-Beiträger
    - "MICK"
    - "stlas"
  verified: true                      # Von Community verifiziert?
  quality_score: 95                   # 0-100, basierend auf Vollständigkeit
```

## Feldgruppen nach Datenquelle

### Auto-Import aus Winget möglich:
- `name` (aus manifest)
- `metadata.publisher` (aus manifest)
- `metadata.homepage` (aus manifest)
- `metadata.license` (aus manifest)
- `identifiers.winget_id` (manifest ID)
- `platforms.windows.downloads[].id/command` (aus manifest)

### Auto-Import aus Flathub möglich:
- `name` (aus app ID)
- `category` (aus categories array)
- `metadata.description` (aus summary)
- `metadata.icon_url` (aus icon URL)
- `platforms.linux.file_types` (aus MIME types)
- `identifiers.flatpak_id` (aus app ID)
- `platforms.linux.downloads[flatpak].*`

### Auto-Import aus Chocolatey möglich:
- `name` (aus package title)
- `metadata.description` (aus description)
- `identifiers.chocolatey_id` (aus package ID)
- `platforms.windows.downloads[chocolatey].*`

### Auto-Import aus Repology möglich:
- Cross-Platform Identifiers
- `identifiers.snap_id`, `flatpak_id`, `apt_package` etc.
- Alternative Distributionspakete

### **MANUELL** sammeln (nicht in APIs):
- `config_paths` - Konfigurationspfade
- `important_files` - Wichtige Dateien
- `exclude_patterns` - Ausschlussmuster
- `migration.*` - Migrations-Hinweise
- `alternatives` - Alternative Programme
- `compatibility.*` - Kompatibilitäts-Infos

## Qualitätsstufen

### Bronze (20 Punkte) - Minimal
```yaml
name: "Firefox"
category: "Browser"
```

### Silber (50 Punkte) - Basis
```yaml
name: "Firefox"
category: "Browser"
identifiers:
  winget_id: "Mozilla.Firefox"
  flatpak_id: "org.mozilla.firefox"
platforms:
  windows:
    available: true
  linux:
    available: true
    downloads:
      - type: "flatpak"
        id: "org.mozilla.firefox"
```

### Gold (80 Punkte) - Erweitert
```yaml
# + Silber +
metadata: {publisher, homepage, description}
platforms:
  windows:
    downloads: [...]
  linux:
    downloads: [...]
migration:
  method: "export_import"
  difficulty: "easy"
```

### Platin (100 Punkte) - Vollständig
```yaml
# + Gold +
platforms:
  windows:
    config_paths: [...]
    important_files: [...]
  linux:
    config_paths: [...]
    important_files: [...]
migration:
  hints: [...]
  restore_steps: [...]
  data_sources: [...]
alternatives: [...]
compatibility: {...}
```

## Verwendung in MigrateMe

### Import-Strategie
1. **Core-DB** (~1000 Programme): Mindestens Gold-Level
2. **Extended-DB** (~10,000 Programme): Mindestens Silber-Level
3. **Community-DB** (unbegrenzt): Mindestens Bronze-Level

### Fallback-Mechanismus
```python
# Wenn Feld fehlt, nutze Standardwerte:
if not program.get('platforms', {}).get('linux', {}).get('downloads'):
    # Fallback: Suche auf Flathub/apt/Repology
    pass

if not program.get('migration', {}).get('method'):
    # Fallback: 'manual_configuration'
    program['migration']['method'] = 'manual_configuration'
```

## Erweiterbarkeit

Das Schema ist bewusst flexibel designed:
- Neue Felder können jederzeit hinzugefügt werden
- Unbekannte Felder werden ignoriert (kein Fehler)
- Optionale Felder können schrittweise ergänzt werden
- Versionierung über `yaml_meta.version`

## Beispiele

Siehe separate Dateien:
- `examples/minimal-firefox.yaml` - Minimal-Beispiel
- `examples/medium-vscode.yaml` - Medium-Beispiel
- `examples/full-firefox.yaml` - Vollständiges Beispiel
