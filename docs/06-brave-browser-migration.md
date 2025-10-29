# 🦁 Brave Browser Migration - Windows → Linux

**Datum:** 2025-10-04
**Ziel:** Alle Tabs, Favoriten, Einstellungen sichern
**Methode:** Brave Sync (empfohlen!) + Manuelles Backup

---

## 🎯 BESTE Methode: Brave Sync

**Brave hat ein eingebautes Sync-System!**

### Vorteile:
```
✅ Synchronisiert ALLES automatisch
✅ Verschlüsselt (End-to-End)
✅ Geräteübergreifend
✅ Kein manueller Export nötig
✅ Funktioniert Windows ↔ Linux perfekt
```

### Was wird synchronisiert:
```
✅ Favoriten/Bookmarks
✅ Offene Tabs (über Geräte hinweg)
✅ Verlauf
✅ Einstellungen
✅ Passwörter (optional)
✅ Extensions
✅ Autofill-Daten
```

---

## 📱 Brave Sync einrichten (JETZT auf Windows)

### Schritt 1: Sync aktivieren

**In Brave auf Windows:**
```
1. Brave öffnen
2. Menü (☰) → Settings → Sync
3. "Start using Sync" klicken
```

### Schritt 2: Sync-Chain erstellen

**Zwei Optionen:**

**Option A: QR-Code (wenn du Handy hast)**
```
1. "Start a new Sync Chain" wählen
2. QR-Code wird angezeigt
3. Mit Handy scannen (Brave App)
```

**Option B: Sync-Code (für später auf Linux)**
```
1. "Start a new Sync Chain" wählen
2. "I have a Sync Code" überspringen
3. "View Sync Code" anklicken
4. Code anzeigen lassen
```

### Schritt 3: Sync-Code SICHERN!

**WICHTIG: Dieser Code ist der Schlüssel!**

```
┌─────────────────────────────────────────┐
│  Sync Code (25 Wörter):                 │
│                                          │
│  word1 word2 word3 word4 word5 ...      │
│                                          │
│  ⚠️  NIEMALS verlieren!                 │
│  ⚠️  An SICHEREM Ort speichern!         │
└─────────────────────────────────────────┘
```

**Code speichern:**
```
1. Code kopieren
2. In Textdatei speichern
3. Backup erstellen:
   → USB-Stick
   → Passwort-Manager
   → Ausdrucken & sicher verwahren
```

### Schritt 4: Was synchronisieren?

**Sync-Einstellungen:**
```
Settings → Sync → Sync Settings

☑ Bookmarks          ✅ JA!
☑ Extensions         ✅ JA!
☑ History            ☑ Optional
☑ Settings           ✅ JA!
☑ Themes             ☑ Optional
☑ Open Tabs          ✅ JA! (wichtig für dich!)
☑ Passwords          ⚠️  NUR wenn du keinen Passwort-Manager nutzt
☑ Addresses          ☑ Optional
```

### Schritt 5: Sync starten

```
1. "Sync Now" klicken
2. Warten bis Sync abgeschlossen
3. Status: "Sync is up to date" ✅
```

---

## 🐧 Brave Sync auf Linux nutzen

**Nach Pop!_OS Installation:**

### Schritt 1: Brave installieren
```bash
sudo apt install curl

sudo curl -fsSLo /usr/share/keyrings/brave-browser-archive-keyring.gpg \
  https://brave-browser-apt-release.s3.brave.com/brave-browser-archive-keyring.gpg

echo "deb [signed-by=/usr/share/keyrings/brave-browser-archive-keyring.gpg] \
  https://brave-browser-apt-release.s3.brave.com/ stable main" | \
  sudo tee /etc/apt/sources.list.d/brave-browser-release.list

sudo apt update
sudo apt install brave-browser
```

### Schritt 2: Sync verbinden
```
1. Brave auf Linux öffnen
2. Settings → Sync
3. "I have a Sync Code" wählen
4. 25-Wörter Code eingeben
5. "Confirm" klicken
6. ✅ ALLES wird synchronisiert!
```

**FERTIG!** 🎉
- Alle Tabs sind da
- Alle Favoriten sind da
- Alle Extensions sind da
- Alle Einstellungen sind da

---

## 💾 Alternative: Manuelles Backup (falls Sync nicht geht)

**Nur als Fallback - Sync ist besser!**

### Bookmarks exportieren

**In Brave:**
```
1. Menü (☰) → Bookmarks → Bookmark Manager
2. ⋮ (Drei Punkte) → Export Bookmarks
3. Speichern als: bookmarks_YYYYMMDD.html
4. Ort: /opt/shared/STEFAN/MICK-Migration/backups/brave/
```

### Offene Tabs sichern (Extension)

**Option A: OneTab Extension**
```
1. Brave Web Store → "OneTab" installieren
2. Alle Tabs öffnen
3. OneTab-Icon klicken → "Send all tabs to OneTab"
4. OneTab → Export URLs
5. Als Textdatei speichern
```

**Option B: Session Buddy Extension**
```
1. "Session Buddy" installieren
2. Aktuelle Session automatisch gespeichert
3. Session → Export
4. Als JSON speichern
```

**Option C: Manuell (schnell & einfach)**
```
1. Alle Tabs auswählen (Ctrl+Click)
2. Rechtsklick → "Add Tabs to Bookmarks"
3. Ordner: "Offene Tabs 2025-10-04"
4. Export wie oben
```

### Passwords exportieren

**NUR wenn nicht Sync genutzt!**
```
Settings → Autofill and passwords → Passwords
→ ⋮ → Export passwords
→ Speichern als: brave_passwords.csv

⚠️  VORSICHT: Klartext-Passwörter!
⚠️  Sichere Speicherung!
⚠️  Danach verschlüsseln oder löschen!
```

### Komplettes Profil sichern

**Brave User Data Ordner:**
```
Windows:
C:\Users\Laszc\AppData\Local\BraveSoftware\Brave-Browser\User Data\

Backup erstellen:
→ "Default" Ordner kopieren
→ "Profile 1" + "Profile 2" kopieren (falls genutzt)
→ "Local State" Datei kopieren
```

**Wichtige Dateien:**
```
Default/
├── Bookmarks           ← Favoriten
├── Preferences         ← Einstellungen
├── History             ← Verlauf
├── Cookies             ← Cookies
├── Login Data          ← Gespeicherte Passwörter (verschlüsselt)
├── Sessions/
│   ├── Tabs_*          ← Offene Tabs
│   └── Session_*       ← Session-State
└── Extensions/         ← Installierte Extensions
```

---

## 🔄 Profil-Migration (Manuell)

**Falls Sync nicht funktioniert:**

### Auf Linux:
```bash
# Brave-Profil-Ort auf Linux
~/.config/BraveSoftware/Brave-Browser/User Data/

# Backup von Windows kopieren
cp -r /mnt/backup/brave/Default ~/.config/BraveSoftware/Brave-Browser/User Data/

# Rechte setzen
chmod -R 700 ~/.config/BraveSoftware/

# Brave starten
brave-browser
```

---

## 📋 Checkliste: Brave Migration

### Vor der Migration (Windows)
```
□ Brave Sync aktiviert
□ Sync-Code gesichert (25 Wörter!)
□ Sync-Code an sicherem Ort (USB/Passwort-Manager)
□ "Sync Now" durchgeführt
□ Status: "Sync is up to date" ✅
□ Sync-Einstellungen geprüft:
   ☑ Bookmarks
   ☑ Open Tabs
   ☑ Extensions
   ☑ Settings
□ Optional: Manuelles Backup zusätzlich
   □ Bookmarks exportiert (.html)
   □ Passwords exportiert (.csv)
```

### Nach Pop!_OS Installation
```
□ Brave installiert (apt)
□ Brave gestartet
□ Sync verbunden (25-Wörter Code)
□ Sync abgeschlossen
□ Bookmarks vorhanden? ✅
□ Offene Tabs vorhanden? ✅
□ Extensions installiert? ✅
□ Einstellungen übernommen? ✅
□ Passwörter vorhanden? (falls aktiviert)
```

---

## 🚨 Troubleshooting

### Problem: "Sync funktioniert nicht"
```
Lösung:
1. Brave komplett schließen
2. Neu starten
3. Settings → Sync → "Sync Now"
4. Warten (kann Minuten dauern!)
```

### Problem: "Sync-Code verloren"
```
⚠️  Ohne Code keine Wiederherstellung!
Lösung:
1. Neuen Sync-Chain auf Windows erstellen
2. DIESMAL Code sichern!
3. Auf Linux neu verbinden
```

### Problem: "Tabs nicht synchronisiert"
```
Lösung:
1. Settings → Sync → "Open Tabs" aktivieren
2. "Sync Now"
3. Auf anderem Gerät: Menu → History → Tabs from other devices
```

### Problem: "Extensions fehlen"
```
Lösung:
1. Extensions werden synchronisiert, ABER:
2. Müssen auf Linux neu aktiviert werden
3. Settings → Extensions
4. Alle aktivieren
```

---

## 💡 MICK-Empfehlung

**NUTZE BRAVE SYNC!**

**Vorteile:**
```
✅ Einfachste Methode
✅ Automatisch & verschlüsselt
✅ Keine manuelle Datei-Kopiererei
✅ Funktioniert perfekt Windows → Linux
✅ Geräteübergreifend (auch Handy!)
```

**Zusätzliches Backup:**
```
✅ Bookmarks als .html exportieren (zur Sicherheit)
✅ Sync-Code an 2-3 Orten speichern
```

**Zeitaufwand:**
- Sync einrichten: 5 Minuten
- Sync-Code sichern: 2 Minuten
- Auf Linux verbinden: 3 Minuten
- **Total: 10 Minuten** ⚡

---

## 📍 Backup-Speicherort

**Falls du manuelles Backup machst:**
```
/opt/shared/STEFAN/MICK-Migration/backups/brave/
├── bookmarks_20251004.html
├── brave_sync_code.txt (25 Wörter!)
├── passwords_20251004.csv (verschlüsseln!)
└── session_tabs_20251004.txt
```

---

**Brave ist PERFEKT für Migration!**
Native Linux-Version identisch mit Windows.
Sync macht Migration zum Kinderspiel! 🚀

---

**MICK-Tipp:** 💡
Aktiviere Sync JETZT (dauert 5 Min), dann kannst du in Ruhe weitermachen.
Brave synchronisiert im Hintergrund alles.
Auf Linux dann einfach mit Code verbinden → FERTIG!
