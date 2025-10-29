#!/usr/bin/env python3
"""
Import-Script für Winget-Manifests

Importiert Programme aus dem offiziellen Winget Repository:
https://github.com/microsoft/winget-pkgs

Erstellt YAML-Dateien im MigrateMe Format v2.0 (Silber-Level)
"""

import os
import sys
import yaml
import json
import subprocess
from pathlib import Path
from typing import Dict, List, Optional
from datetime import datetime

# Kategorie-Mapping von Winget Tags zu deutschen Kategorien
TAG_TO_CATEGORY = {
    # Browser
    'browser': 'Browser',
    'web': 'Browser',
    'firefox': 'Browser',
    'chrome': 'Browser',
    'edge': 'Browser',

    # Entwicklung
    'development': 'Entwicklung',
    'developer': 'Entwicklung',
    'ide': 'Entwicklung',
    'editor': 'Entwicklung',
    'code': 'Entwicklung',
    'programming': 'Entwicklung',
    'git': 'Entwicklung',

    # Multimedia
    'media': 'Multimedia',
    'video': 'Multimedia',
    'audio': 'Multimedia',
    'music': 'Multimedia',
    'player': 'Multimedia',
    'streaming': 'Multimedia',

    # Spiele
    'game': 'Spiele',
    'gaming': 'Spiele',
    'games': 'Spiele',

    # Produktivität
    'productivity': 'Produktivität',
    'office': 'Büro',
    'document': 'Büro',
    'spreadsheet': 'Büro',
    'presentation': 'Büro',

    # Kommunikation
    'communication': 'Kommunikation',
    'chat': 'Kommunikation',
    'messenger': 'Kommunikation',
    'email': 'Kommunikation',
    'mail': 'Kommunikation',
    'discord': 'Kommunikation',
    'slack': 'Kommunikation',
    'teams': 'Kommunikation',

    # Dienstprogramme
    'utility': 'Dienstprogramme',
    'utilities': 'Dienstprogramme',
    'tool': 'Dienstprogramme',
    'tools': 'Dienstprogramme',

    # Sicherheit
    'security': 'Sicherheit',
    'antivirus': 'Sicherheit',
    'firewall': 'Sicherheit',
    'vpn': 'Sicherheit',

    # Backup & Sync
    'backup': 'Backup & Sync',
    'sync': 'Backup & Sync',
    'cloud': 'Backup & Sync',
    'storage': 'Backup & Sync',

    # Grafik
    'graphics': 'Grafik',
    'image': 'Grafik',
    'photo': 'Grafik',
    'design': 'Grafik',
    'drawing': 'Grafik',

    # System
    'system': 'System',
    'driver': 'System',
    'hardware': 'System',

    # Netzwerk
    'network': 'Netzwerk',
    'ftp': 'Netzwerk',
    'remote': 'Netzwerk',

    # Bildung
    'education': 'Bildung',
    'learning': 'Bildung',

    # Wissenschaft
    'science': 'Wissenschaft',
    'research': 'Wissenschaft',
}


def map_tags_to_category(tags: List[str]) -> str:
    """
    Mappt Winget-Tags auf deutsche Kategorien

    Args:
        tags: Liste von Tags aus Winget Manifest

    Returns:
        Deutsche Kategorie (oder "Sonstiges" als Fallback)
    """
    if not tags:
        return "Sonstiges"

    # Normalisiere Tags (lowercase, ohne Sonderzeichen)
    normalized_tags = [tag.lower().strip() for tag in tags]

    # Suche nach direkten Matches
    for tag in normalized_tags:
        if tag in TAG_TO_CATEGORY:
            return TAG_TO_CATEGORY[tag]

    # Suche nach Teil-Matches (z.B. "web-browser" matched "browser")
    for tag in normalized_tags:
        for keyword, category in TAG_TO_CATEGORY.items():
            if keyword in tag or tag in keyword:
                return category

    # Fallback
    return "Sonstiges"


def parse_winget_manifest(manifest_path: Path) -> Optional[Dict]:
    """
    Parst ein Winget Manifest (YAML oder JSON)

    Args:
        manifest_path: Pfad zum Manifest

    Returns:
        Dictionary mit Manifest-Daten oder None bei Fehler
    """
    try:
        with open(manifest_path, 'r', encoding='utf-8') as f:
            data = yaml.safe_load(f)
            return data
    except Exception as e:
        print(f"⚠️ Fehler beim Parsen von {manifest_path}: {e}")
        return None


def find_manifests(winget_repo_path: Path, limit: Optional[int] = None) -> List[Path]:
    """
    Findet alle Manifest-Dateien im Winget Repository

    Args:
        winget_repo_path: Pfad zum geclonten winget-pkgs Repository
        limit: Optional - maximale Anzahl zu importierender Programme

    Returns:
        Liste von Pfaden zu .installer.yaml oder .yaml Dateien
    """
    manifests_dir = winget_repo_path / "manifests"

    if not manifests_dir.exists():
        print(f"❌ Manifests-Verzeichnis nicht gefunden: {manifests_dir}")
        return []

    print(f"🔍 Suche Manifests in {manifests_dir}...")

    # Suche nach .installer.yaml oder .yaml Dateien
    installer_yamls = list(manifests_dir.rglob("*.installer.yaml"))

    if not installer_yamls:
        # Fallback: alle .yaml Dateien
        installer_yamls = list(manifests_dir.rglob("*.yaml"))

    print(f"✅ {len(installer_yamls)} Manifests gefunden")

    if limit:
        installer_yamls = installer_yamls[:limit]
        print(f"⚠️ Limitiere auf {limit} Programme")

    return installer_yamls


def convert_to_migrateme_format(manifest: Dict, winget_id: str) -> Dict:
    """
    Konvertiert Winget Manifest zu MigrateMe YAML Format v2.0

    Args:
        manifest: Geparste Winget Manifest-Daten
        winget_id: Winget Package Identifier

    Returns:
        Dictionary im MigrateMe Format (Silber-Level)
    """
    # Name extrahieren
    name = manifest.get('PackageName') or manifest.get('DisplayName') or winget_id.split('.')[-1]

    # Tags extrahieren
    tags = manifest.get('Tags', [])
    if isinstance(tags, str):
        tags = [tags]

    # Kategorie mappen
    category = map_tags_to_category(tags)

    # Basis-Struktur (Silber-Level)
    migrateme_data = {
        'name': name,
        'category': category,

        'identifiers': {
            'winget_id': winget_id
        },

        'metadata': {},

        'platforms': {
            'windows': {
                'available': True,
                'native': True,
                'downloads': [
                    {
                        'type': 'winget',
                        'id': winget_id,
                        'command': f'winget install {winget_id}',
                        'recommended': True
                    }
                ]
            }
        },

        'yaml_meta': {
            'version': '2.0',
            'last_updated': datetime.now().strftime('%Y-%m-%d'),
            'contributors': ['winget-import'],
            'quality_score': 40  # Silber-Level (Basis)
        }
    }

    # Optionale Metadaten hinzufügen
    if manifest.get('Publisher'):
        migrateme_data['metadata']['publisher'] = manifest['Publisher']

    if manifest.get('PackageUrl'):
        migrateme_data['metadata']['homepage'] = manifest['PackageUrl']

    if manifest.get('License'):
        migrateme_data['metadata']['license'] = manifest['License']

    if manifest.get('ShortDescription'):
        migrateme_data['metadata']['description'] = manifest['ShortDescription']
    elif manifest.get('Description'):
        migrateme_data['metadata']['description'] = manifest['Description']

    if tags:
        migrateme_data['metadata']['keywords'] = tags

    # Installer-URL (falls verfügbar)
    installers = manifest.get('Installers', [])
    if installers and isinstance(installers, list) and len(installers) > 0:
        installer_url = installers[0].get('InstallerUrl')
        if installer_url:
            migrateme_data['platforms']['windows']['downloads'].append({
                'type': 'installer',
                'url': installer_url,
                'notes': 'Direkter Download vom Hersteller'
            })

    return migrateme_data


def save_migrateme_yaml(data: Dict, output_dir: Path) -> bool:
    """
    Speichert MigrateMe YAML-Datei

    Args:
        data: MigrateMe-Daten
        output_dir: Ausgabe-Verzeichnis

    Returns:
        True bei Erfolg, False bei Fehler
    """
    try:
        # Dateiname: name.yaml (sanitized)
        name = data['name']
        filename = name.lower().replace(' ', '-').replace('/', '-')
        filename = ''.join(c for c in filename if c.isalnum() or c in '-_.')
        filename = f"{filename}.yaml"

        output_path = output_dir / filename

        with open(output_path, 'w', encoding='utf-8') as f:
            yaml.dump(data, f, allow_unicode=True, default_flow_style=False, sort_keys=False)

        return True

    except Exception as e:
        print(f"⚠️ Fehler beim Speichern von {data['name']}: {e}")
        return False


def clone_winget_repo(target_dir: Path) -> bool:
    """
    Clont das Winget Repository (falls noch nicht vorhanden)

    Args:
        target_dir: Ziel-Verzeichnis für Clone

    Returns:
        True bei Erfolg, False bei Fehler
    """
    if target_dir.exists():
        print(f"✅ Winget Repository bereits vorhanden: {target_dir}")
        return True

    print(f"📥 Clone Winget Repository nach {target_dir}...")
    print("⚠️ Warnung: Das Repository ist ~500 MB groß und kann einige Minuten dauern!")

    try:
        subprocess.run([
            'git', 'clone',
            '--depth', '1',  # Shallow clone für schnelleren Download
            'https://github.com/microsoft/winget-pkgs.git',
            str(target_dir)
        ], check=True)

        print("✅ Repository erfolgreich geclont")
        return True

    except subprocess.CalledProcessError as e:
        print(f"❌ Fehler beim Clonen: {e}")
        return False


def main():
    """Haupt-Import-Funktion"""

    print("=" * 60)
    print("MigrateMe - Winget Import Script")
    print("=" * 60)
    print()

    # Konfiguration
    BASE_DIR = Path("/opt/shared/STEFAN/MICK-Migration")
    WINGET_REPO_DIR = BASE_DIR / "temp" / "winget-pkgs"
    OUTPUT_DIR = BASE_DIR / "database" / "imported" / "winget"

    # Limit für Tests (None = alle importieren)
    IMPORT_LIMIT = 100  # Starte mit 100 Programmen zum Testen

    # Erstelle Ausgabe-Verzeichnis
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    # Clone Repository (falls nötig)
    if not clone_winget_repo(WINGET_REPO_DIR):
        print("❌ Konnte Winget Repository nicht clonen. Abbruch.")
        return 1

    # Finde Manifests
    manifests = find_manifests(WINGET_REPO_DIR, limit=IMPORT_LIMIT)

    if not manifests:
        print("❌ Keine Manifests gefunden. Abbruch.")
        return 1

    # Import-Statistiken
    stats = {
        'total': len(manifests),
        'success': 0,
        'failed': 0,
        'skipped': 0,
        'categories': {}
    }

    print()
    print(f"🚀 Starte Import von {stats['total']} Programmen...")
    print()

    # Importiere jedes Manifest
    for i, manifest_path in enumerate(manifests, 1):
        # Extrahiere Winget ID aus Pfad (z.B. manifests/m/Mozilla/Firefox/... → Mozilla.Firefox)
        parts = manifest_path.parts
        try:
            # Finde "manifests" im Pfad
            manifests_idx = parts.index('manifests')
            # ID ist Publisher.Product (z.B. Mozilla.Firefox)
            publisher = parts[manifests_idx + 2]
            product = parts[manifests_idx + 3]
            winget_id = f"{publisher}.{product}"
        except (ValueError, IndexError):
            print(f"⚠️ Kann Winget-ID nicht extrahieren aus {manifest_path}")
            stats['skipped'] += 1
            continue

        # Parse Manifest
        manifest = parse_winget_manifest(manifest_path)
        if not manifest:
            stats['failed'] += 1
            continue

        # Konvertiere zu MigrateMe Format
        migrateme_data = convert_to_migrateme_format(manifest, winget_id)

        # Speichere
        if save_migrateme_yaml(migrateme_data, OUTPUT_DIR):
            stats['success'] += 1

            # Kategorie-Statistik
            category = migrateme_data['category']
            stats['categories'][category] = stats['categories'].get(category, 0) + 1

            # Progress
            if i % 10 == 0:
                print(f"📊 Fortschritt: {i}/{stats['total']} ({i*100//stats['total']}%) - "
                      f"✅ {stats['success']} | ❌ {stats['failed']} | ⏭️ {stats['skipped']}")
        else:
            stats['failed'] += 1

    # Abschluss-Statistik
    print()
    print("=" * 60)
    print("Import abgeschlossen!")
    print("=" * 60)
    print(f"✅ Erfolgreich: {stats['success']}")
    print(f"❌ Fehlgeschlagen: {stats['failed']}")
    print(f"⏭️ Übersprungen: {stats['skipped']}")
    print()
    print("📁 Ausgabe-Verzeichnis:", OUTPUT_DIR)
    print()
    print("📊 Kategorien-Verteilung:")
    for category, count in sorted(stats['categories'].items(), key=lambda x: x[1], reverse=True):
        percentage = count * 100 / stats['success']
        print(f"  {category:20s}: {count:4d} ({percentage:5.1f}%)")

    return 0


if __name__ == "__main__":
    sys.exit(main())
