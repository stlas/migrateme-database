#!/usr/bin/env python3
"""
MigrateMe Database - System Scan Data Donation Script
======================================================

Dieses Script scannt dein System und erstellt eine anonymisierte Liste
deiner installierten Programme. Du kannst diese Daten zur MigrateMe
Community-Datenbank beitragen!

🔒 DATENSCHUTZ:
- Keine persönlichen Daten (kein Name, keine Pfade, keine IPs)
- Nur Programmnamen und grundlegende Metadaten
- Du siehst ALLE Daten BEVOR du zustimmst
- Komplett Open Source - du kannst den Code prüfen!

📊 WAS WIRD GESAMMELT:
- Programmname
- Version (optional)
- Kategorie (falls erkennbar)
- Betriebssystem (z.B. "Windows 11", "Ubuntu 22.04")

❌ WAS WIRD NICHT GESAMMELT:
- Benutzername, Computername
- Dateipfade, Installationsverzeichnisse
- IP-Adressen, Hardware-IDs
- Nutzungsstatistiken, Logs
- Persönliche Dokumente oder Dateien

🎯 VERWENDUNG:
Die Daten helfen zu verstehen:
- Welche Programme sind am beliebtesten
- Welche Linux-Alternativen werden benötigt
- Wo fehlen noch Migrations-Guides

Danke für deine Unterstützung! 🙏
"""

import platform
import json
import uuid
import subprocess
from datetime import datetime
from pathlib import Path
from typing import List, Dict, Optional


class SystemScanner:
    """Scannt installierte Programme auf verschiedenen Plattformen"""

    def __init__(self):
        self.os_type = platform.system()
        self.os_version = self._get_os_version()

    def _get_os_version(self) -> str:
        """Ermittelt OS-Version (anonymisiert)"""
        try:
            if self.os_type == "Windows":
                return f"Windows {platform.release()}"
            elif self.os_type == "Linux":
                # Lese /etc/os-release für Distro-Info
                try:
                    with open('/etc/os-release', 'r') as f:
                        lines = f.readlines()
                        distro = "Linux"
                        version = ""
                        for line in lines:
                            if line.startswith('NAME='):
                                distro = line.split('=')[1].strip().strip('"')
                            elif line.startswith('VERSION='):
                                version = line.split('=')[1].strip().strip('"')
                        return f"{distro} {version}".strip()
                except:
                    return "Linux"
            elif self.os_type == "Darwin":
                return f"macOS {platform.mac_ver()[0]}"
            else:
                return self.os_type
        except:
            return self.os_type

    def scan_windows(self) -> List[Dict]:
        """Scannt Windows-Programme via winget"""
        programs = []
        try:
            # Versuche winget
            result = subprocess.run(
                ['winget', 'list'],
                capture_output=True,
                text=True,
                encoding='utf-8',
                errors='ignore'
            )

            if result.returncode == 0:
                lines = result.stdout.split('\n')
                # Überspringe Header
                for line in lines[2:]:
                    if line.strip() and not line.startswith('-'):
                        parts = line.split()
                        if len(parts) >= 2:
                            name = parts[0]
                            version = parts[1] if len(parts) > 1 else "unknown"
                            programs.append({
                                'name': name,
                                'version': version,
                                'source': 'winget'
                            })
        except Exception as e:
            print(f"⚠️  Winget nicht verfügbar: {e}")

        # Fallback: Registry (falls winget nicht funktioniert)
        if not programs:
            try:
                import winreg
                programs = self._scan_windows_registry()
            except:
                pass

        return programs

    def _scan_windows_registry(self) -> List[Dict]:
        """Fallback: Liest installierte Programme aus der Registry"""
        programs = []
        try:
            import winreg
            reg_paths = [
                r"SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall",
                r"SOFTWARE\WOW6432Node\Microsoft\Windows\CurrentVersion\Uninstall"
            ]

            for reg_path in reg_paths:
                try:
                    registry_key = winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, reg_path)
                    for i in range(winreg.QueryInfoKey(registry_key)[0]):
                        try:
                            subkey_name = winreg.EnumKey(registry_key, i)
                            subkey = winreg.OpenKey(registry_key, subkey_name)
                            try:
                                name = winreg.QueryValueEx(subkey, "DisplayName")[0]
                                version = winreg.QueryValueEx(subkey, "DisplayVersion")[0]
                                programs.append({
                                    'name': name,
                                    'version': version,
                                    'source': 'registry'
                                })
                            except:
                                pass
                            winreg.CloseKey(subkey)
                        except:
                            continue
                    winreg.CloseKey(registry_key)
                except:
                    continue
        except Exception as e:
            print(f"⚠️  Registry-Scan fehlgeschlagen: {e}")

        return programs

    def scan_linux(self) -> List[Dict]:
        """Scannt Linux-Programme (apt, dnf, pacman, flatpak, snap)"""
        programs = []

        # APT (Debian/Ubuntu)
        try:
            result = subprocess.run(
                ['dpkg', '-l'],
                capture_output=True,
                text=True
            )
            if result.returncode == 0:
                for line in result.stdout.split('\n'):
                    if line.startswith('ii'):
                        parts = line.split()
                        if len(parts) >= 3:
                            programs.append({
                                'name': parts[1],
                                'version': parts[2],
                                'source': 'apt'
                            })
        except:
            pass

        # DNF (Fedora/RHEL)
        try:
            result = subprocess.run(
                ['dnf', 'list', 'installed'],
                capture_output=True,
                text=True
            )
            if result.returncode == 0:
                for line in result.stdout.split('\n')[1:]:
                    parts = line.split()
                    if len(parts) >= 2:
                        programs.append({
                            'name': parts[0].split('.')[0],
                            'version': parts[1],
                            'source': 'dnf'
                        })
        except:
            pass

        # Pacman (Arch)
        try:
            result = subprocess.run(
                ['pacman', '-Q'],
                capture_output=True,
                text=True
            )
            if result.returncode == 0:
                for line in result.stdout.split('\n'):
                    parts = line.split()
                    if len(parts) >= 2:
                        programs.append({
                            'name': parts[0],
                            'version': parts[1],
                            'source': 'pacman'
                        })
        except:
            pass

        # Flatpak
        try:
            result = subprocess.run(
                ['flatpak', 'list', '--app'],
                capture_output=True,
                text=True
            )
            if result.returncode == 0:
                for line in result.stdout.split('\n'):
                    parts = line.split('\t')
                    if len(parts) >= 2:
                        programs.append({
                            'name': parts[0],
                            'version': parts[2] if len(parts) > 2 else 'unknown',
                            'source': 'flatpak'
                        })
        except:
            pass

        # Snap
        try:
            result = subprocess.run(
                ['snap', 'list'],
                capture_output=True,
                text=True
            )
            if result.returncode == 0:
                for line in result.stdout.split('\n')[1:]:
                    parts = line.split()
                    if len(parts) >= 2:
                        programs.append({
                            'name': parts[0],
                            'version': parts[1],
                            'source': 'snap'
                        })
        except:
            pass

        return programs

    def scan_macos(self) -> List[Dict]:
        """Scannt macOS-Programme (Homebrew, App Store)"""
        programs = []

        # Homebrew
        try:
            result = subprocess.run(
                ['brew', 'list', '--versions'],
                capture_output=True,
                text=True
            )
            if result.returncode == 0:
                for line in result.stdout.split('\n'):
                    parts = line.split()
                    if len(parts) >= 2:
                        programs.append({
                            'name': parts[0],
                            'version': parts[1],
                            'source': 'homebrew'
                        })
        except:
            pass

        # Applications folder
        try:
            apps_dir = Path('/Applications')
            if apps_dir.exists():
                for app in apps_dir.glob('*.app'):
                    programs.append({
                        'name': app.stem,
                        'version': 'unknown',
                        'source': 'applications'
                    })
        except:
            pass

        return programs

    def scan(self) -> List[Dict]:
        """Scannt System und gibt Programme zurück"""
        print(f"🔍 Scanne {self.os_version}...")

        if self.os_type == "Windows":
            return self.scan_windows()
        elif self.os_type == "Linux":
            return self.scan_linux()
        elif self.os_type == "Darwin":
            return self.scan_macos()
        else:
            print(f"❌ Plattform {self.os_type} wird noch nicht unterstützt")
            return []


def anonymize_data(programs: List[Dict], os_version: str) -> Dict:
    """
    Erstellt anonymisierte Datenstruktur

    🔒 WICHTIG: Entfernt alle persönlichen Informationen!
    """
    # Dedupliziere Programme
    unique_programs = {}
    for prog in programs:
        name = prog['name']
        if name not in unique_programs:
            unique_programs[name] = prog

    # Erstelle anonyme Datenstruktur
    return {
        'scan_id': str(uuid.uuid4()),  # Zufällige ID
        'timestamp': datetime.now().isoformat(),
        'database_version': '2.0',
        'source_os': os_version,
        'total_programs': len(unique_programs),
        'programs': [
            {
                'name': prog['name'],
                'version': prog.get('version', 'unknown'),
                'source': prog.get('source', 'unknown')
            }
            for prog in unique_programs.values()
        ]
    }


def show_preview(data: Dict):
    """Zeigt Preview der zu sendenden Daten"""
    print("\n" + "="*70)
    print("📊 PREVIEW DER DATEN DIE GETEILT WERDEN")
    print("="*70)
    print(f"\n🔑 Scan-ID: {data['scan_id']}")
    print(f"📅 Zeitstempel: {data['timestamp']}")
    print(f"💻 Betriebssystem: {data['source_os']}")
    print(f"📦 Anzahl Programme: {data['total_programs']}")
    print(f"\n📋 Erste 10 Programme (Beispiel):\n")

    for i, prog in enumerate(data['programs'][:10], 1):
        print(f"  {i:2d}. {prog['name']:40s} (v{prog['version']})")

    if data['total_programs'] > 10:
        print(f"\n  ... und {data['total_programs'] - 10} weitere Programme")

    print("\n" + "="*70)
    print("\n✅ DATENSCHUTZ-CHECK:")
    print("  ✓ Keine Benutzernamen")
    print("  ✓ Keine Dateipfade")
    print("  ✓ Keine IP-Adressen")
    print("  ✓ Nur Programmnamen und Versionen")
    print("="*70 + "\n")


def save_data(data: Dict) -> Path:
    """Speichert Daten in JSON-Datei"""
    output_dir = Path.cwd() / 'scan_donations'
    output_dir.mkdir(exist_ok=True)

    filename = f"scan_{data['scan_id']}.json"
    filepath = output_dir / filename

    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    return filepath


def main():
    print("""
╔═══════════════════════════════════════════════════════════════════╗
║                                                                   ║
║        MigrateMe Database - System Scan Data Donation            ║
║                                                                   ║
║  Hilf der Community indem du deine Programmliste teilst! 🙏      ║
║                                                                   ║
╚═══════════════════════════════════════════════════════════════════╝

🔒 100% TRANSPARENT & PRIVAT:
   Dieses Script ist Open Source - du kannst jeden Schritt nachvollziehen!

📖 Was passiert:
   1. Scannt deine installierten Programme
   2. Entfernt ALLE persönlichen Daten
   3. Zeigt dir eine PREVIEW
   4. Du entscheidest ob du teilst
   5. Erstellt anonyme JSON-Datei

❓ Fragen? Lies die Dokumentation:
   https://github.com/stlas/migrateme-database/blob/main/CONTRIBUTING.md

""")

    input("Drücke ENTER um zu starten...")
    print()

    # 1. System scannen
    scanner = SystemScanner()
    programs = scanner.scan()

    if not programs:
        print("❌ Keine Programme gefunden!")
        print("   Stelle sicher dass du die nötigen Rechte hast.")
        return

    print(f"✅ {len(programs)} Programme gefunden!")

    # 2. Daten anonymisieren
    print("\n🔒 Anonymisiere Daten...")
    anonymous_data = anonymize_data(programs, scanner.os_version)

    # 3. Preview zeigen
    show_preview(anonymous_data)

    # 4. Bestätigung einholen
    print("\n❓ Möchtest du diese Daten zur MigrateMe-Datenbank beitragen?")
    print("   (y/n) ", end='')
    response = input().lower()

    if response not in ['y', 'yes', 'j', 'ja']:
        print("\n❌ Abgebrochen. Keine Daten wurden gespeichert.")
        return

    # 5. Daten speichern
    print("\n💾 Speichere Daten...")
    filepath = save_data(anonymous_data)
    print(f"✅ Gespeichert: {filepath}")

    print(f"""
╔═══════════════════════════════════════════════════════════════════╗
║                     DANKE FÜR DEINEN BEITRAG! 🎉                  ║
╚═══════════════════════════════════════════════════════════════════╝

📤 NÄCHSTE SCHRITTE:

1. 📧 Email-Option:
   Sende die Datei an: contribute@migrateme.org
   Datei: {filepath.name}

2. 🐙 GitHub-Option:
   - Gehe zu: https://github.com/stlas/migrateme-database/issues/new
   - Titel: "Data Donation: {anonymous_data['source_os']}"
   - Inhalt: Füge den Dateiinhalt ein

3. 🔀 Pull Request (für Fortgeschrittene):
   - Fork das Repository
   - Füge die Datei zu /community_scans/ hinzu
   - Erstelle einen Pull Request

Die Community dankt dir! 💚

Deine Daten helfen:
  ✓ Fehlende Programme zu identifizieren
  ✓ Linux-Alternativen zu priorisieren
  ✓ Migrations-Erfolgsraten zu messen
  ✓ Die Datenbank zu verbessern

═══════════════════════════════════════════════════════════════════

""")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n❌ Abgebrochen durch User.")
    except Exception as e:
        print(f"\n\n❌ Fehler: {e}")
        print("Bitte melde diesen Fehler auf GitHub:")
        print("https://github.com/stlas/migrateme-database/issues")
