#!/usr/bin/env python3
"""
Merge-Script für MigrateMe Datenbank

Kombiniert importierte Daten aus mehreren Quellen:
- Winget (Windows)
- Flathub (Linux)
- Chocolatey (Windows)
- Repology (Cross-Platform)

Cross-Referenziert Programme und erstellt vollständige Einträge mit
Informationen für Windows UND Linux.
"""

import os
import sys
import yaml
from pathlib import Path
from typing import Dict, List, Optional, Tuple
from datetime import datetime
from difflib import SequenceMatcher


def load_yaml(file_path: Path) -> Optional[Dict]:
    """Lädt YAML-Datei"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return yaml.safe_load(f)
    except Exception as e:
        print(f"⚠️ Fehler beim Laden von {file_path}: {e}")
        return None


def save_yaml(data: Dict, file_path: Path) -> bool:
    """Speichert YAML-Datei"""
    try:
        with open(file_path, 'w', encoding='utf-8') as f:
            yaml.dump(data, f, allow_unicode=True, default_flow_style=False, sort_keys=False)
        return True
    except Exception as e:
        print(f"⚠️ Fehler beim Speichern von {file_path}: {e}")
        return False


def normalize_name(name: str) -> str:
    """
    Normalisiert Programmnamen für Matching

    Examples:
        "Mozilla Firefox" → "mozillafirefox"
        "VS Code" → "vscode"
        "7-Zip" → "7zip"
    """
    normalized = name.lower()
    normalized = normalized.replace('-', '').replace('_', '').replace(' ', '')
    normalized = ''.join(c for c in normalized if c.isalnum())
    return normalized


def calculate_similarity(name1: str, name2: str) -> float:
    """
    Berechnet Ähnlichkeit zwischen zwei Namen (0.0 - 1.0)

    Args:
        name1: Erster Name
        name2: Zweiter Name

    Returns:
        Ähnlichkeits-Score (0.0 = völlig unterschiedlich, 1.0 = identisch)
    """
    normalized1 = normalize_name(name1)
    normalized2 = normalize_name(name2)

    # Exact match
    if normalized1 == normalized2:
        return 1.0

    # Sequence matching
    similarity = SequenceMatcher(None, normalized1, normalized2).ratio()

    # Bonus wenn einer im anderen enthalten ist
    if normalized1 in normalized2 or normalized2 in normalized1:
        similarity = max(similarity, 0.85)

    return similarity


def find_match(
    program: Dict,
    candidates: List[Dict],
    similarity_threshold: float = 0.8
) -> Optional[Tuple[Dict, float]]:
    """
    Findet passendes Programm in Kandidaten-Liste

    Args:
        program: Zu suchendes Programm
        candidates: Liste von Kandidaten
        similarity_threshold: Minimale Ähnlichkeit (0.0 - 1.0)

    Returns:
        (Gefundenes Programm, Similarity-Score) oder None
    """
    best_match = None
    best_score = 0.0

    program_name = program['name']

    for candidate in candidates:
        candidate_name = candidate['name']

        # Berechne Ähnlichkeit
        score = calculate_similarity(program_name, candidate_name)

        # Bonus für gleiche Kategorie
        if program.get('category') == candidate.get('category'):
            score *= 1.1  # 10% Bonus

        if score >= similarity_threshold and score > best_score:
            best_match = candidate
            best_score = score

    if best_match:
        return (best_match, best_score)
    return None


def merge_programs(winget_data: Dict, flathub_data: Dict) -> Dict:
    """
    Merged zwei Programm-Einträge (Winget + Flathub)

    Args:
        winget_data: Windows-Daten (von Winget)
        flathub_data: Linux-Daten (von Flathub)

    Returns:
        Gemergte Daten mit Windows UND Linux Informationen
    """
    # Start mit Winget-Daten als Basis
    merged = winget_data.copy()

    # Name: Bevorzuge längeren/vollständigeren Namen
    if len(flathub_data['name']) > len(winget_data['name']):
        merged['name'] = flathub_data['name']

    # Kategorie: Bevorzuge Flathub (bessere Kategorisierung)
    if flathub_data.get('category') and flathub_data['category'] != 'Sonstiges':
        merged['category'] = flathub_data['category']

    # Identifiers zusammenführen
    if 'identifiers' not in merged:
        merged['identifiers'] = {}

    merged['identifiers'].update(flathub_data.get('identifiers', {}))

    # Metadaten zusammenführen (Flathub hat oft bessere Beschreibungen)
    if 'metadata' not in merged:
        merged['metadata'] = {}

    flathub_metadata = flathub_data.get('metadata', {})

    # Überschreibe nur wenn Flathub-Wert besser/vollständiger ist
    for key, value in flathub_metadata.items():
        if key not in merged['metadata']:
            merged['metadata'][key] = value
        elif key == 'description' and len(value) > len(merged['metadata'].get(key, '')):
            merged['metadata'][key] = value
        elif key == 'keywords':
            # Keywords kombinieren (unique)
            existing_keywords = merged['metadata'].get('keywords', [])
            combined = list(set(existing_keywords + value))
            merged['metadata']['keywords'] = combined

    # Linux-Plattform hinzufügen
    if 'platforms' not in merged:
        merged['platforms'] = {}

    merged['platforms']['linux'] = flathub_data['platforms']['linux']

    # Quality Score erhöhen (Cross-Platform = besser)
    if 'yaml_meta' not in merged:
        merged['yaml_meta'] = {}

    # Gold-Level wenn beide Plattformen verfügbar
    merged['yaml_meta']['quality_score'] = 70
    merged['yaml_meta']['sources'] = ['winget', 'flathub']
    merged['yaml_meta']['last_updated'] = datetime.now().strftime('%Y-%m-%d')

    return merged


def load_source_database(source_dir: Path) -> List[Dict]:
    """Lädt alle YAML-Dateien aus Quell-Verzeichnis"""
    programs = []

    if not source_dir.exists():
        print(f"⚠️ Verzeichnis nicht gefunden: {source_dir}")
        return programs

    yaml_files = list(source_dir.glob("*.yaml"))

    for yaml_file in yaml_files:
        data = load_yaml(yaml_file)
        if data:
            programs.append(data)

    return programs


def main():
    """Haupt-Merge-Funktion"""

    print("=" * 60)
    print("MigrateMe - Database Merger")
    print("=" * 60)
    print()

    # Konfiguration
    BASE_DIR = Path("/opt/shared/STEFAN/MICK-Migration")
    WINGET_DIR = BASE_DIR / "database" / "imported" / "winget"
    FLATHUB_DIR = BASE_DIR / "database" / "imported" / "flathub"
    OUTPUT_DIR = BASE_DIR / "database" / "merged"

    SIMILARITY_THRESHOLD = 0.75  # 75% Ähnlichkeit für Match

    # Erstelle Ausgabe-Verzeichnis
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    # Lade Datenbanken
    print("📥 Lade Winget-Datenbank...")
    winget_programs = load_source_database(WINGET_DIR)
    print(f"✅ {len(winget_programs)} Windows-Programme geladen")

    print("📥 Lade Flathub-Datenbank...")
    flathub_programs = load_source_database(FLATHUB_DIR)
    print(f"✅ {len(flathub_programs)} Linux-Programme geladen")

    if not winget_programs and not flathub_programs:
        print("❌ Keine Programme gefunden. Bitte zuerst Import-Scripts ausführen!")
        return 1

    print()
    print("🔄 Starte Cross-Referenzierung...")
    print()

    # Statistiken
    stats = {
        'cross_platform': 0,    # Programme auf beiden Plattformen
        'windows_only': 0,       # Nur Windows
        'linux_only': 0,         # Nur Linux
        'total_merged': 0
    }

    matched_flathub_indices = set()  # Bereits gematchte Flathub-Programme

    # Phase 1: Match Winget → Flathub
    for i, winget_prog in enumerate(winget_programs, 1):
        # Suche Match in Flathub
        match_result = find_match(
            winget_prog,
            flathub_programs,
            similarity_threshold=SIMILARITY_THRESHOLD
        )

        if match_result:
            flathub_prog, similarity = match_result
            flathub_idx = flathub_programs.index(flathub_prog)
            matched_flathub_indices.add(flathub_idx)

            # Merge
            merged = merge_programs(winget_prog, flathub_prog)

            # Speichere
            filename = f"{normalize_name(merged['name'])}.yaml"
            save_yaml(merged, OUTPUT_DIR / filename)

            stats['cross_platform'] += 1

            if i % 10 == 0:
                print(f"🔍 Match gefunden: {winget_prog['name']} ↔ {flathub_prog['name']} "
                      f"(Ähnlichkeit: {similarity:.2f})")

        else:
            # Kein Match - nur Windows
            filename = f"{normalize_name(winget_prog['name'])}.yaml"
            save_yaml(winget_prog, OUTPUT_DIR / filename)

            stats['windows_only'] += 1

        stats['total_merged'] += 1

        # Progress
        if i % 50 == 0:
            print(f"📊 Fortschritt: {i}/{len(winget_programs)} Winget-Programme verarbeitet")

    # Phase 2: Übrige Flathub-Programme (kein Winget-Match)
    print()
    print("📝 Verarbeite Linux-exklusive Programme...")

    for i, flathub_prog in enumerate(flathub_programs):
        if i not in matched_flathub_indices:
            # Nur Linux
            filename = f"{normalize_name(flathub_prog['name'])}.yaml"
            save_yaml(flathub_prog, OUTPUT_DIR / filename)

            stats['linux_only'] += 1
            stats['total_merged'] += 1

    # Abschluss-Statistik
    print()
    print("=" * 60)
    print("Merge abgeschlossen!")
    print("=" * 60)
    print(f"✅ Gesamt Programme: {stats['total_merged']}")
    print(f"🔄 Cross-Platform: {stats['cross_platform']}")
    print(f"🪟 Nur Windows: {stats['windows_only']}")
    print(f"🐧 Nur Linux: {stats['linux_only']}")
    print()

    # Prozentuale Verteilung
    if stats['total_merged'] > 0:
        cross_pct = stats['cross_platform'] * 100 / stats['total_merged']
        win_pct = stats['windows_only'] * 100 / stats['total_merged']
        lin_pct = stats['linux_only'] * 100 / stats['total_merged']

        print("📊 Verteilung:")
        print(f"  Cross-Platform: {cross_pct:.1f}%")
        print(f"  Windows-Only:   {win_pct:.1f}%")
        print(f"  Linux-Only:     {lin_pct:.1f}%")
        print()

    print("📁 Ausgabe-Verzeichnis:", OUTPUT_DIR)

    return 0


if __name__ == "__main__":
    sys.exit(main())
