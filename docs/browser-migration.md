# Browser & MediathekView Migration Guide

**MICK Migration Assistant** - Teil der RASSELBANDE
**Datum:** 2025-10-21
**User:** stlas (Windows: Laszc)

---

## Backup-Status

✅ **Backup wird erstellt**

**Backup-Pfad:** `/opt/shared/STEFAN/MICK-Migration/backups/20251021-190653/`

**Gesicherte Programme:**

| Programm | Windows-Größe | Status | Priorität |
|----------|---------------|--------|-----------|
| **Firefox** | 283 MB | ✅ Wird gesichert | 🔥 Hoch |
| **Chrome** | 5.6 GB | ✅ Wird gesichert | 🔥 Hoch |
| **Brave** | 1.2 GB | ✅ Wird gesichert | ⭐ Mittel |
| **Arc** | - | ❌ Nicht installiert | - |
| **MediathekView** | 501 MB | ✅ Wird gesichert | ⭐ Mittel |
| **Thunderbird** | 5.9 GB | ✅ Bereits gesichert | 🔥 Hoch |

**Gesamtgröße:** ~13.5 GB

---

## 🦊 Firefox Migration

### Windows-Profil
- **Pfad:** `/mnt/c/Users/Laszc/AppData/Roaming/Mozilla/Firefox`
- **Aktives Profil:** `gsg32bm4.default-release-1740002229220` (283 MB)
- **Alte Profile:** Mehrere (werden alle gesichert)

### Migration nach Linux

#### Option A: Profil-Ordner komplett ersetzen (Empfohlen)

```bash
# 1. Firefox auf Linux installieren
sudo apt install firefox
# Oder Flatpak:
flatpak install flathub org.mozilla.firefox

# 2. Firefox einmal starten und wieder schließen
firefox

# 3. Linux-Firefox-Verzeichnis
LINUX_FF="$HOME/.mozilla/firefox"
# Oder bei Flatpak: $HOME/.var/app/org.mozilla.firefox/.mozilla/firefox

# 4. Windows-Backup kopieren
cp -r "/opt/shared/STEFAN/MICK-Migration/backups/20251021-190653/Firefox" "$HOME/Firefox-Backup"

# 5. Aktuelles Linux-Profil finden und ersetzen
FF_PROFILE=$(grep "Path=" "$LINUX_FF/profiles.ini" | grep "default-release" | cut -d'=' -f2)
rm -rf "$LINUX_FF/$FF_PROFILE"
cp -r "$HOME/Firefox-Backup/Profiles/gsg32bm4.default-release-1740002229220" "$LINUX_FF/$FF_PROFILE"

# 6. Permissions setzen
chmod -R u+w "$LINUX_FF/$FF_PROFILE"
```

#### Option B: Firefox Sync (Alternativ)

Falls du Firefox Sync nutzt, kannst du auch einfach:
1. Auf Windows: Firefox Sync aktivieren
2. Auf Linux: Mit gleichem Account anmelden
3. ⚠️ Aber: Einige Daten (z.B. Sitzungen) werden nicht synchronisiert

### Was wird migriert?
✅ Lesezeichen
✅ Verlauf
✅ Passwörter
✅ Cookies & Sitzungen
✅ Einstellungen & Präferenzen
✅ Add-ons & Erweiterungen
✅ Suchmaschinen
✅ Formulardaten

---

## 🟢 Chrome Migration

### Windows-Profil
- **Pfad:** `/mnt/c/Users/Laszc/AppData/Local/Google/Chrome/User Data`
- **Größe:** 5.6 GB (!!)
- **Profile:** Default + evtl. weitere

### Migration nach Linux

⚠️ **Wichtig:** Chrome ist NICHT Open Source. Auf Linux besser **Chromium** verwenden!

#### Option A: Chromium (Empfohlen)

```bash
# 1. Chromium installieren
sudo apt install chromium-browser
# Oder Flatpak:
flatpak install flathub org.chromium.Chromium

# 2. Windows Chrome User Data kopieren
LINUX_CHROMIUM="$HOME/.config/chromium"
# Oder Flatpak: $HOME/.var/app/org.chromium.Chromium/config/chromium

# 3. Chromium einmal starten und schließen
chromium-browser

# 4. User Data ersetzen
rm -rf "$LINUX_CHROMIUM/Default"
cp -r "/opt/shared/STEFAN/MICK-Migration/backups/20251021-190653/Chrome/Default" "$LINUX_CHROMIUM/"

# 5. Permissions setzen
chmod -R u+w "$LINUX_CHROMIUM"
```

#### Option B: Google Chrome auf Linux

```bash
# Chrome für Linux herunterladen
wget https://dl.google.com/linux/direct/google-chrome-stable_current_amd64.deb
sudo dpkg -i google-chrome-stable_current_amd64.deb
sudo apt-get install -f

# User Data wie oben, aber nach:
LINUX_CHROME="$HOME/.config/google-chrome"
```

#### Option C: Chrome Sync (Einfachste Methode)

1. Auf Windows: Chrome-Sync aktivieren (chrome://settings/syncSetup)
2. Auf Linux: Chrome/Chromium installieren, anmelden
3. Alles wird automatisch synchronisiert

### Was wird migriert?
✅ Lesezeichen
✅ Verlauf
✅ Passwörter (verschlüsselt)
✅ Einstellungen
✅ Erweiterungen
✅ Apps
✅ Autofill-Daten
⚠️ Cookies (evtl. Probleme wegen Verschlüsselung)

---

## 🦁 Brave Migration

### Windows-Profil
- **Pfad:** `/mnt/c/Users/Laszc/AppData/Local/BraveSoftware/Brave-Browser/User Data`
- **Größe:** 1.2 GB
- **Profile:** Default

### Migration nach Linux

```bash
# 1. Brave installieren
sudo curl -fsSLo /usr/share/keyrings/brave-browser-archive-keyring.gpg https://brave-browser-apt-release.s3.brave.com/brave-browser-archive-keyring.gpg
echo "deb [signed-by=/usr/share/keyrings/brave-browser-archive-keyring.gpg] https://brave-browser-apt-release.s3.brave.com/ stable main" | sudo tee /etc/apt/sources.list.d/brave-browser-release.list
sudo apt update
sudo apt install brave-browser

# Oder Flatpak:
flatpak install flathub com.brave.Browser

# 2. User Data kopieren
LINUX_BRAVE="$HOME/.config/BraveSoftware/Brave-Browser"
# Oder Flatpak: $HOME/.var/app/com.brave.Browser/config/BraveSoftware/Brave-Browser

# 3. Brave einmal starten und schließen
brave-browser

# 4. User Data ersetzen
rm -rf "$LINUX_BRAVE/Default"
cp -r "/opt/shared/STEFAN/MICK-Migration/backups/20251021-190653/Brave/Default" "$LINUX_BRAVE/"

# 5. Permissions setzen
chmod -R u+w "$LINUX_BRAVE"
```

### Brave Sync (Alternativ)

Brave hat ein eingebautes Sync-System:
1. Windows: brave://settings/braveSync/setup → Code erstellen
2. Linux: Brave installieren → Mit Code verbinden
3. Alles wird synchronisiert

---

## 📺 MediathekView Migration

### Windows-Daten
- **Pfad:** `/mnt/c/Users/Laszc/.mediathek3`
- **Größe:** 501 MB
  - `filme.json`: 474 MB (Filmdatenbank)
  - `history.db`: 9 MB (Download-Historie)
  - `downloadAbos.txt`: 5.3 MB (Abos)
  - `settings.xml`: 128 KB (Einstellungen)

### Was wird migriert?

✅ **Einstellungen** (UI, Filter, etc.)
✅ **Download-Abos** (automatische Downloads)
✅ **Download-Historie** (welche Filme bereits gesehen/geladen)
✅ **Filmdatenbank** (kann neu geladen werden, spart aber ~10 Min.)
✅ **Lesezeichen**
✅ **Suchverlauf**
❌ **Bereits heruntergeladene Videos** (liegen woanders, manuell kopieren)

### Migration nach Linux

MediathekView ist plattformübergreifend (Java) - die Konfiguration ist 1:1 übertragbar!

```bash
# 1. MediathekView auf Linux installieren
sudo apt install mediathekview
# Oder Download von: https://mediathekview.de/download/

# 2. MediathekView NICHT starten!

# 3. Konfiguration kopieren
cp -r "/opt/shared/STEFAN/MICK-Migration/backups/20251021-190653/MediathekView" "$HOME/.mediathek3"

# 4. Permissions setzen
chmod -R u+w "$HOME/.mediathek3"

# 5. MediathekView starten
mediathekview
```

### Download-Pfad anpassen

Nach der Migration:
1. MediathekView öffnen
2. **Einstellungen** → **Download** → **Speicherort**
3. Neuen Linux-Pfad eintragen (z.B. `$HOME/Videos/Mediathek`)

### Heruntergeladene Videos migrieren

Falls du bereits heruntergeladene Videos behalten willst:

```bash
# 1. Finde Windows-Download-Ordner
# (meist C:\Users\Laszc\Videos oder ein anderer Ordner)

# 2. Kopiere Videos
cp -r "/mnt/c/Users/Laszc/Videos/Mediathek" "$HOME/Videos/Mediathek"

# 3. In MediathekView: Speicherort auf neuen Pfad setzen
```

---

## 🔧 Troubleshooting

### Browser startet nicht / Profil-Fehler

```bash
# Permissions prüfen
chmod -R u+w ~/.mozilla/firefox
chmod -R u+w ~/.config/chromium
chmod -R u+w ~/.config/BraveSoftware

# Bei Flatpak:
chmod -R u+w ~/.var/app/org.mozilla.firefox
chmod -R u+w ~/.var/app/org.chromium.Chromium
chmod -R u+w ~/.var/app/com.brave.Browser
```

### Passwörter fehlen (Chrome/Brave)

Windows-Passwörter sind mit Windows-Schlüsselbund verschlüsselt.

**Lösung:**
1. Export auf Windows: `chrome://settings/passwords` → **Export**
2. CSV-Datei kopieren
3. Auf Linux: `chrome://settings/passwords` → **Import**

### Erweiterungen fehlen

Meistens werden Erweiterungen automatisch neu installiert. Falls nicht:
- Erweiterungen manuell aus Store installieren
- Settings bleiben erhalten (wenn Profil kopiert wurde)

### MediathekView: Filmliste leer

```bash
# Filmliste neu laden
# In MediathekView: Datei → Filmliste aktualisieren
# Oder: F5 drücken

# Falls filme.json beschädigt:
rm ~/.mediathek3/filme.json
# MediathekView neu starten → lädt neue Liste
```

---

## 📊 Backup-Überblick

### Dateien & Ordner

```
backups/20251021-190653/
├── Firefox/               (283 MB)
│   ├── Profiles/
│   │   └── gsg32bm4.default-release-1740002229220/
│   └── profiles.ini
├── Chrome/                (5.6 GB)
│   └── User Data/
│       ├── Default/
│       └── ...
├── Brave/                 (1.2 GB)
│   └── User Data/
│       └── Default/
├── MediathekView/         (501 MB)
│   ├── filme.json
│   ├── history.db
│   ├── downloadAbos.txt
│   └── settings.xml
└── Thunderbird/           (5.9 GB)
    └── Profiles/
        └── o96pg407.default-release/
```

### Prioritäten für die Migration

**🔥 Kritisch (Sofort nach Linux-Installation):**
- Firefox (Daily Driver?)
- Chrome/Brave (Daily Driver?)
- Thunderbird (E-Mails)

**⭐ Wichtig (Innerhalb 1 Woche):**
- MediathekView (falls aktiv genutzt)

**💡 Optional:**
- Alte Browser-Profile (falls benötigt)

---

## 🚀 Nächste Schritte

### Sofort:
1. ✅ Backup erstellt und gesichert
2. ⏳ Backup auf USB-Stick/externe Festplatte kopieren (Sicherheit!)

### Nach Linux-Installation:
1. Browser installieren (Firefox, Chromium, Brave)
2. Profile wiederherstellen (siehe oben)
3. Testen: Login, Passwörter, Erweiterungen
4. MediathekView installieren & Konfiguration kopieren

### Empfehlung:
- **Primärer Browser:** Firefox (native Linux-Version, beste Integration)
- **Chromium statt Chrome:** Open Source, gleiche Features
- **Brave:** Falls Privacy-Features wichtig sind

---

## 📝 Zusätzliche Notizen

### Flatpak vs. Native Installation

**Flatpak (Sandboxed):**
- ✅ Neueste Versionen
- ✅ Sicherer (isoliert)
- ✅ Distribution-unabhängig
- ⚠️ Komplexere Dateipfade
- ⚠️ Evtl. Performance-Einbußen

**Native (APT):**
- ✅ Bessere System-Integration
- ✅ Schneller
- ✅ Einfachere Pfade
- ⚠️ Evtl. ältere Versionen

### Browser-Empfehlung für Linux

| Browser | Pro | Contra |
|---------|-----|--------|
| **Firefox** | Native Linux-Support, Open Source, beste Integration | - |
| **Chromium** | Chrome ohne Google, Open Source | Etwas weniger Features als Chrome |
| **Brave** | Privacy, Tor-Integration, Crypto | Kleinere Community |
| **Chrome** | Vollständige Google-Integration | Closed Source, Telemetrie |

---

**Erstellt von:** MICK (Migration Assistant)
**Teil von:** RASSELBANDE AI Collective
**Kontakt:** stlas
