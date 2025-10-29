# Thunderbird Migration Guide

**MICK Migration Assistant** - Teil der RASSELBANDE
**Datum:** 2025-10-21
**User:** stlas (Windows: Laszc)

---

## Backup-Status

✅ **Backup erfolgreich erstellt**

**Backup-Pfad:** `/opt/shared/STEFAN/MICK-Migration/backups/20251021-182543/Thunderbird/`
**Größe:** 5.9 GB
**Profile:**
- `o96pg407.default-release` (5.9 GB) - **Aktives Profil**
- `9sgydo3p.default` (8 KB) - Altes Profil

---

## Windows → Linux Migration

### 1. Thunderbird auf Linux installieren

```bash
# Debian/Ubuntu
sudo apt update
sudo apt install thunderbird

# Oder Flatpak (empfohlen für neueste Version)
flatpak install flathub org.mozilla.Thunderbird
```

### 2. Backup wiederherstellen

**Wichtig:** Thunderbird muss einmal gestartet werden, um die Profilstruktur zu erstellen!

#### Methode A: Profil-Verzeichnis ersetzen (Empfohlen)

```bash
# 1. Thunderbird einmal starten und wieder schließen
thunderbird

# 2. Linux Thunderbird-Profil lokalisieren
LINUX_TB_DIR="$HOME/.thunderbird"
# Oder bei Flatpak: $HOME/.var/app/org.mozilla.Thunderbird/.thunderbird

# 3. Aktuelles Linux-Profil finden
TB_PROFILE=$(grep "Path=" "$LINUX_TB_DIR/profiles.ini" | head -1 | cut -d'=' -f2)

# 4. Linux-Profil löschen
rm -rf "$LINUX_TB_DIR/$TB_PROFILE"

# 5. Windows-Profil kopieren
cp -r "/opt/shared/STEFAN/MICK-Migration/backups/20251021-182543/Thunderbird/Profiles/o96pg407.default-release" \
     "$LINUX_TB_DIR/$TB_PROFILE"

# 6. Permissions setzen
chmod -R u+w "$LINUX_TB_DIR/$TB_PROFILE"
```

#### Methode B: Manuelle Profil-Konfiguration

```bash
# 1. Windows-Profil nach Linux kopieren
LINUX_TB_DIR="$HOME/.thunderbird"
mkdir -p "$LINUX_TB_DIR/Profiles"

cp -r "/opt/shared/STEFAN/MICK-Migration/backups/20251021-182543/Thunderbird/Profiles/o96pg407.default-release" \
     "$LINUX_TB_DIR/Profiles/"

# 2. profiles.ini bearbeiten
cat > "$LINUX_TB_DIR/profiles.ini" << 'EOF'
[General]
StartWithLastProfile=1
Version=2

[Profile0]
Name=default-release
IsRelative=1
Path=Profiles/o96pg407.default-release
Default=1
EOF

# 3. Thunderbird starten
thunderbird
```

---

## Was wird migriert?

Das Thunderbird-Profil enthält **alle** deine Daten:

✅ **E-Mail-Konten** (IMAP/POP3-Einstellungen)
✅ **Alle E-Mails** (Inbox, gesendete, Ordner)
✅ **Adressbücher** (Kontakte)
✅ **Kalender** (falls Lightning/Calendar verwendet)
✅ **Filter und Regeln**
✅ **Add-ons und Erweiterungen**
✅ **Identitäten und Signaturen**
✅ **Gespeicherte Passwörter** (verschlüsselt)
✅ **Einstellungen und Anpassungen**

---

## Troubleshooting

### Problem: Thunderbird startet nicht oder zeigt Fehler

```bash
# Permissions prüfen
chmod -R u+w ~/.thunderbird

# Oder bei Flatpak
chmod -R u+w ~/.var/app/org.mozilla.Thunderbird/.thunderbird
```

### Problem: E-Mails werden nicht angezeigt

1. Thunderbird schließen
2. Profil-Verzeichnis prüfen:
   ```bash
   ls -lh ~/.thunderbird/Profiles/*/
   ```
3. Sicherstellen, dass die Dateien vorhanden sind:
   - `prefs.js` (Einstellungen)
   - `Mail/` (E-Mails)
   - `ImapMail/` (IMAP-Cache)

### Problem: Passwörter fehlen

```bash
# Prüfen ob key4.db vorhanden ist
ls -lh ~/.thunderbird/Profiles/*/key4.db

# Falls nicht, aus Backup kopieren
cp /opt/shared/STEFAN/MICK-Migration/backups/20251021-182543/Thunderbird/Profiles/o96pg407.default-release/key4.db \
   ~/.thunderbird/Profiles/*/
```

---

## Backup-Struktur

```
Thunderbird/
├── Crash Reports/
├── Pending Pings/
├── Profiles/
│   ├── 9sgydo3p.default/          # Alt, leer
│   └── o96pg407.default-release/  # ⭐ Aktives Profil (5.9 GB)
│       ├── Mail/                  # Lokale E-Mails
│       ├── ImapMail/              # IMAP-Cache
│       ├── calendar-data/         # Kalender
│       ├── prefs.js               # Einstellungen
│       ├── key4.db                # Passwörter
│       ├── abook.sqlite           # Adressbuch
│       └── ...
├── installs.ini
└── profiles.ini
```

---

## Nächste Schritte

1. ✅ Backup erstellt und gesichert
2. ⏳ Linux-System vorbereiten
3. ⏳ Thunderbird auf Linux installieren
4. ⏳ Profil wiederherstellen (siehe oben)
5. ⏳ E-Mail-Konten testen (Senden/Empfangen)
6. ⏳ Add-ons prüfen (ggf. neu installieren)

---

## Zusätzliche Hinweise

### Flatpak vs. Native Installation

**Flatpak** (empfohlen):
- ✅ Neueste Version
- ✅ Sandboxed/Sicherer
- ✅ Distribution-unabhängig
- ⚠️ Profil-Pfad: `~/.var/app/org.mozilla.Thunderbird/.thunderbird`

**Native Installation**:
- ✅ Bessere System-Integration
- ✅ Einfacherer Dateizugriff
- ⚠️ Profil-Pfad: `~/.thunderbird`

### Backup auf zweitem Standort

Empfehlung: Zusätzliches Backup auf externem Medium erstellen!

```bash
# Auf USB-Stick kopieren
cp -r /opt/shared/STEFAN/MICK-Migration/backups/20251021-182543/Thunderbird/ \
     /media/usb-stick/thunderbird-backup/

# Oder komprimieren für Cloud-Upload
tar -czf ~/thunderbird-backup-20251021.tar.gz \
   /opt/shared/STEFAN/MICK-Migration/backups/20251021-182543/Thunderbird/
```

---

**Erstellt von:** MICK (Migration Assistant)
**Teil von:** RASSELBANDE AI Collective
**Kontakt:** stlas
