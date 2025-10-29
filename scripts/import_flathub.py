#!/usr/bin/env python3
"""
Import-Script für Flathub

Importiert Programme aus Flathub API v2:
https://flathub.org/api/v2/

Erstellt YAML-Dateien im MigrateMe Format v2.0 (Silber/Gold-Level)
"""

import os
import sys
import yaml
import json
import time
import requests
from pathlib import Path
from typing import Dict, List, Optional
from datetime import datetime

# API-Konfiguration
FLATHUB_API_BASE = "https://flathub.org/api/v2"
FLATHUB_API_SEARCH = f"{FLATHUB_API_BASE}/search"
FLATHUB_API_APPSTREAM = f"{FLATHUB_API_BASE}/appstream"

# Kategorie-Übersetzung (FreeDesktop.org Standard → Deutsch)
FLATHUB_CATEGORY_DE = {
    # Haupt-Kategorien
    'AudioVideo': 'Multimedia',
    'Audio': 'Audio',
    'Video': 'Video',
    'Development': 'Entwicklung',
    'Education': 'Bildung',
    'Game': 'Spiele',
    'Graphics': 'Grafik',
    'Network': 'Netzwerk',
    'Office': 'Büro',
    'Science': 'Wissenschaft',
    'Settings': 'Einstellungen',
    'System': 'System',
    'Utility': 'Dienstprogramme',

    # Sub-Kategorien (spezifischer)
    'WebBrowser': 'Browser',
    'Email': 'Kommunikation',
    'InstantMessaging': 'Kommunikation',
    'Chat': 'Kommunikation',
    'TextEditor': 'Entwicklung',
    'IDE': 'Entwicklung',
    'Debugger': 'Entwicklung',
    'RevisionControl': 'Entwicklung',
    'Photography': 'Grafik',
    'Scanning': 'Grafik',
    'VectorGraphics': 'Grafik',
    'RasterGraphics': 'Grafik',
    'Publishing': 'Büro',
    'Calendar': 'Büro',
    'ContactManagement': 'Büro',
    'Database': 'Büro',
    'Spreadsheet': 'Büro',
    'WordProcessor': 'Büro',
    'RemoteAccess': 'Netzwerk',
    'FileTransfer': 'Netzwerk',
    'P2P': 'Netzwerk',
    'Security': 'Sicherheit',
    'DesktopSettings': 'Einstellungen',
    'Accessibility': 'Barrierefreiheit',
    'Archiving': 'Dienstprogramme',
    'Compression': 'Dienstprogramme',
    'FileTools': 'Dienstprogramme',
    'TerminalEmulator': 'System',
    'FileManager': 'System',
    'Monitor': 'System',

    # Fallback
    'Other': 'Sonstiges'
}


def translate_category(flathub_categories: List[str]) -> str:
    """
    Übersetzt Flathub-Kategorie ins Deutsche

    Args:
        flathub_categories: Liste von FreeDesktop.org Kategorien

    Returns:
        Deutsche Kategorie
    """
    if not flathub_categories:
        return "Sonstiges"

    # Nehme die erste (spezifischste) Kategorie
    # Flathub sortiert von spezifisch → allgemein
    for category in flathub_categories:
        if category in FLATHUB_CATEGORY_DE:
            return FLATHUB_CATEGORY_DE[category]

    # Fallback
    return "Sonstiges"


def fetch_flathub_apps(limit: Optional[int] = None) -> List[str]:
    """
    Holt Liste aller App-IDs von Flathub

    Args:
        limit: Optional - maximale Anzahl Apps

    Returns:
        Liste von Flatpak App-IDs
    """
    print("📥 Lade App-Liste von Flathub...")

    try:
        # Suche nach allen Apps (leere Query = alle)
        response = requests.get(
            FLATHUB_API_SEARCH,
            params={'q': '', 'per_page': 1000},  # Max 1000 per request
            timeout=30
        )
        response.raise_for_status()

        data = response.json()
        apps = data.get('hits', [])

        app_ids = [app['app_id'] for app in apps]

        print(f"✅ {len(app_ids)} Apps gefunden")

        if limit:
            app_ids = app_ids[:limit]
            print(f"⚠️ Limitiere auf {limit} Apps")

        return app_ids

    except Exception as e:
        print(f"❌ Fehler beim Laden der App-Liste: {e}")
        return []


def fetch_app_details(app_id: str) -> Optional[Dict]:
    """
    Holt detaillierte Informationen zu einer App

    Args:
        app_id: Flatpak App-ID (z.B. "org.mozilla.firefox")

    Returns:
        Dictionary mit App-Details oder None bei Fehler
    """
    try:
        # Flathub API v2: /api/v2/appstream/{app_id}
        url = f"{FLATHUB_API_APPSTREAM}/{app_id}"

        response = requests.get(url, timeout=10)
        response.raise_for_status()

        data = response.json()
        return data

    except Exception as e:
        print(f"⚠️ Fehler beim Laden von {app_id}: {e}")
        return None


def convert_to_migrateme_format(app_data: Dict, app_id: str) -> Dict:
    """
    Konvertiert Flathub-Daten zu MigrateMe YAML Format v2.0

    Args:
        app_data: Flathub API Response
        app_id: Flatpak App-ID

    Returns:
        Dictionary im MigrateMe Format (Gold-Level)
    """
    # Name extrahieren
    name = app_data.get('name', app_id.split('.')[-1])

    # Kategorien
    categories = app_data.get('categories', [])
    category = translate_category(categories)

    # Metadaten
    metadata = {}

    if app_data.get('developer_name'):
        metadata['publisher'] = app_data['developer_name']

    if app_data.get('urls', {}).get('homepage'):
        metadata['homepage'] = app_data['urls']['homepage']

    if app_data.get('project_license'):
        metadata['license'] = app_data['project_license']

    # Beschreibung (kurz oder lang)
    if app_data.get('summary'):
        metadata['description'] = app_data['summary']
    elif app_data.get('description'):
        # Beschreibung ist oft HTML/Markdown - nehme ersten Absatz
        description = app_data['description'].split('\n')[0]
        if len(description) > 200:
            description = description[:197] + "..."
        metadata['description'] = description

    if app_data.get('icon'):
        metadata['icon_url'] = app_data['icon']

    # Keywords
    keywords = []
    if app_data.get('keywords'):
        keywords = app_data['keywords']

    # Dateitypen (MIME types)
    file_types = []
    if app_data.get('mimetypes'):
        # Konvertiere MIME types zu Dateiendungen
        mime_to_ext = {
            'text/html': '.html',
            'text/xml': '.xml',
            'image/jpeg': '.jpg',
            'image/png': '.png',
            'image/svg+xml': '.svg',
            'application/pdf': '.pdf',
            'application/json': '.json',
            # ... weitere mappings
        }

        for mimetype in app_data['mimetypes']:
            if mimetype in mime_to_ext:
                file_types.append(mime_to_ext[mimetype])

    # Basis-Struktur (Gold-Level)
    migrateme_data = {
        'name': name,
        'category': category,

        'identifiers': {
            'flatpak_id': app_id
        },

        'metadata': metadata,

        'platforms': {
            'linux': {
                'available': True,
                'native': True,
                'downloads': [
                    {
                        'type': 'flatpak',
                        'id': app_id,
                        'command': f'flatpak install flathub {app_id}',
                        'recommended': True,
                        'notes': 'Sandboxed, automatische Updates, funktioniert auf allen Distros'
                    }
                ]
            }
        },

        'yaml_meta': {
            'version': '2.0',
            'last_updated': datetime.now().strftime('%Y-%m-%d'),
            'contributors': ['flathub-import'],
            'quality_score': 60  # Gold-Level (mit Metadaten)
        }
    }

    # Optionale Felder
    if keywords:
        migrateme_data['metadata']['keywords'] = keywords

    if file_types:
        migrateme_data['platforms']['linux']['file_types'] = file_types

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
        # Dateiname: app-id.yaml (z.B. org.mozilla.firefox.yaml)
        app_id = data['identifiers']['flatpak_id']
        filename = f"{app_id}.yaml"

        output_path = output_dir / filename

        with open(output_path, 'w', encoding='utf-8') as f:
            yaml.dump(data, f, allow_unicode=True, default_flow_style=False, sort_keys=False)

        return True

    except Exception as e:
        print(f"⚠️ Fehler beim Speichern von {data['name']}: {e}")
        return False


def main():
    """Haupt-Import-Funktion"""

    print("=" * 60)
    print("MigrateMe - Flathub Import Script")
    print("=" * 60)
    print()

    # Konfiguration
    BASE_DIR = Path("/opt/shared/STEFAN/MICK-Migration")
    OUTPUT_DIR = BASE_DIR / "database" / "imported" / "flathub"

    # Limit für Tests (None = alle importieren)
    IMPORT_LIMIT = 100  # Starte mit 100 Apps zum Testen

    # Rate Limiting (Flathub: ~60 requests/min)
    DELAY_BETWEEN_REQUESTS = 1.0  # 1 Sekunde Pause

    # Erstelle Ausgabe-Verzeichnis
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    # Hole App-Liste
    app_ids = fetch_flathub_apps(limit=IMPORT_LIMIT)

    if not app_ids:
        print("❌ Keine Apps gefunden. Abbruch.")
        return 1

    # Import-Statistiken
    stats = {
        'total': len(app_ids),
        'success': 0,
        'failed': 0,
        'skipped': 0,
        'categories': {}
    }

    print()
    print(f"🚀 Starte Import von {stats['total']} Apps...")
    print(f"⏱️ Geschätzte Dauer: ~{stats['total'] * DELAY_BETWEEN_REQUESTS / 60:.1f} Minuten")
    print()

    # Importiere jede App
    for i, app_id in enumerate(app_ids, 1):
        # Rate Limiting
        if i > 1:
            time.sleep(DELAY_BETWEEN_REQUESTS)

        # Hole App-Details
        app_data = fetch_app_details(app_id)
        if not app_data:
            stats['failed'] += 1
            continue

        # Konvertiere zu MigrateMe Format
        migrateme_data = convert_to_migrateme_format(app_data, app_id)

        # Speichere
        if save_migrateme_yaml(migrateme_data, OUTPUT_DIR):
            stats['success'] += 1

            # Kategorie-Statistik
            category = migrateme_data['category']
            stats['categories'][category] = stats['categories'].get(category, 0) + 1

            # Progress
            if i % 10 == 0:
                elapsed_time = i * DELAY_BETWEEN_REQUESTS
                remaining_time = (stats['total'] - i) * DELAY_BETWEEN_REQUESTS
                print(f"📊 Fortschritt: {i}/{stats['total']} ({i*100//stats['total']}%) - "
                      f"✅ {stats['success']} | ❌ {stats['failed']} | "
                      f"⏱️ Verbleibend: ~{remaining_time/60:.1f} Min")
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
        percentage = count * 100 / stats['success'] if stats['success'] > 0 else 0
        print(f"  {category:20s}: {count:4d} ({percentage:5.1f}%)")

    return 0


if __name__ == "__main__":
    sys.exit(main())
