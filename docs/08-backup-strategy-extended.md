# 💾 Erweiterte Backup-Strategie

**Datum:** 2025-10-04
**Problem:** C: Drive ist 95% voll (~433GB Daten)
**Risiko:** Bei Clean-Install gehen ALLE Daten auf C: verloren!

---

## 🎯 Deine Situation

**Was MICK bereits gesichert hat (583MB):**
```
✅ SSH-Keys
✅ Git-Config
✅ VSCode-Settings
✅ Dokumente (User/Documents)
✅ Desktop
```

**Was NOCH NICHT gesichert ist:**
```
⚠️  Downloads (~?? GB)
⚠️  Pictures (~?? GB)
⚠️  Videos (~?? GB)
⚠️  Music (~?? GB)
⚠️  Firefox-Profile (Bookmarks, Passwörter)
⚠️  Thunderbird-Profile (E-Mails!)
⚠️  Projekt-Verzeichnisse (Development)
⚠️  SQL Server Datenbanken
⚠️  VM-Images (VMware, VirtualBox)
⚠️  DaVinci Resolve Projekte
⚠️  GIMP/Blender/Audacity Projekte
⚠️  Brave (falls kein Sync genutzt)
```

---

## 📊 Backup-Optionen

### Option 1: Vollständiges C: Image (SICHERSTE!)

**Tools die du hast:**
- Macrium Reflect Free ✅ (installiert)
- O&O DiskImage ✅ (installiert)
- AOMEI Backupper ✅ (installiert)

**Vorteile:**
```
✅ 1:1 Kopie von kompletter C: Partition
✅ ALLES ist gesichert (Programme + Daten)
✅ Windows komplett wiederherstellbar
✅ Bei Problemen: Zurück zu Windows
✅ Maximale Sicherheit
```

**Nachteile:**
```
❌ C: ist 95% voll = ~433 GB!
❌ Komprimiert: ~200-300 GB
❌ Braucht externe Festplatte (500GB+)
❌ Dauert 2-4 Stunden
```

**Empfohlen wenn:**
- Du externe Festplatte hast
- Du maximale Sicherheit willst
- Du ggf. zurück zu Windows möchtest

---

### Option 2: Erweitertes Selektives Backup

**Mit MICK Extended Backup Script:**

```bash
/opt/shared/STEFAN/MICK-Migration/scripts/extended-backup.sh
```

**Sichert:**
```
✅ Documents, Desktop, Downloads
✅ Pictures, Videos, Music
✅ SSH-Keys, Git-Config
✅ VSCode, Firefox, Thunderbird
✅ Projekt-Verzeichnisse (auto-detect)
```

**Größe:** 50-150 GB (abhängig von deinen Daten)
**Dauer:** 1-3 Stunden
**Ziel:** /opt/shared oder A: Drive möglich

**Vorteile:**
```
✅ Schneller als Image
✅ Nur wichtige Daten
✅ Kein externes Laufwerk nötig
✅ Auf NAS (/opt/shared) möglich
```

**Nachteile:**
```
❌ NICHT alle Daten (nur User-Ordner)
❌ Programme nicht gesichert
❌ System-Einstellungen weg
❌ Versteckte Daten evtl. vergessen
```

**Empfohlen wenn:**
- Keine externe Festplatte
- Du weißt wo deine wichtigen Daten liegen
- Programme sind egal (neu installieren OK)

---

### Option 3: Hybrid (MEINE EMPFEHLUNG!)

**Kombination aus beiden:**

**Schritt 1: Extended Backup (JETZT)**
```bash
# Sichere wichtigste Daten
/opt/shared/STEFAN/MICK-Migration/scripts/extended-backup.sh

→ User-Ordner
→ Projekt-Verzeichnisse
→ Browser-Profile
→ E-Mail-Archive
```

**Schritt 2: Image (wenn externe HDD vorhanden)**
```
# Macrium Reflect
1. Externe Festplatte anschließen
2. Macrium Reflect öffnen
3. C: Drive → Image
4. Kompression: Hoch
5. Start

→ Komplettes Safety-Net!
```

**Schritt 3: Wichtiges manuell kopieren**
```
Spezielle Daten die Script evtl. nicht findet:
□ SQL Server DBs (.mdf/.ldf)
□ VM-Images (.vmdk, .vdi)
□ DaVinci Projekte (.drp)
□ Große Mediatheken
□ Wo liegen diese bei dir?
```

---

## 🗺️ Wo liegen deine Daten?

**Hilf mir, das herauszufinden:**

### Entwicklungs-Daten
```
Wo liegen deine Projekte?
□ C:\Users\Laszc\Projects\
□ C:\Users\Laszc\Development\
□ C:\Users\Laszc\Code\
□ C:\Users\Laszc\workspace\
□ Andere: _______________
```

### SQL Server Datenbanken
```
Wo liegen die .mdf/.ldf Dateien?
Standard: C:\Program Files\Microsoft SQL Server\...
→ Wichtig: Wo genau bei dir?
```

### Virtuelle Maschinen
```
VMware VMs (.vmdk):
Standard: C:\Users\Laszc\Documents\Virtual Machines\
Größe? _______________

VirtualBox VMs (.vdi):
Standard: C:\Users\Laszc\VirtualBox VMs\
Größe? _______________
```

### Multimedia-Projekte
```
DaVinci Resolve Projekte:
Wo: _______________
Größe: _______________

GIMP/Blender/Audacity:
Wo: _______________
Größe: _______________
```

### Medien-Bibliotheken
```
Große Foto-Sammlungen:
Wo: Pictures? Oder woanders?
Größe: _______________

Video-Sammlungen:
Wo: Videos? Oder woanders?
Größe: _______________

Musik-Bibliothek:
Wo: Music? Oder woanders?
Größe: _______________
```

---

## 💡 Konkrete Handlungsempfehlung

### Schritt 1: Daten lokalisieren (JETZT)

**Finde heraus wo deine wichtigen Daten liegen:**

```bash
# Größte Verzeichnisse finden (WSL Terminal)
cd /mnt/c/Users/Laszc
du -h --max-depth=2 | sort -hr | head -20

# Zeigt dir die 20 größten Ordner
→ Notiere wo deine wichtigen Daten sind!
```

### Schritt 2: Extended Backup ausführen (30 Min)

```bash
/opt/shared/STEFAN/MICK-Migration/scripts/extended-backup.sh
```

**Sichert automatisch:**
- User-Ordner (Documents, Pictures, etc.)
- Browser-Profile
- Configs
- Auto-erkannte Projekt-Verzeichnisse

### Schritt 3: Spezielle Daten manuell (1-2h)

**Manuell kopieren:**
```bash
# Beispiel: SQL Server DBs
cp -r "/mnt/c/Program Files/Microsoft SQL Server/..." \
      /opt/shared/STEFAN/MICK-Migration/backups/sql-server/

# Beispiel: VM-Images
cp -r "/mnt/c/Users/Laszc/VirtualBox VMs" \
      /opt/shared/STEFAN/MICK-Migration/backups/vms/

# Beispiel: Projekte
cp -r "/mnt/c/Users/Laszc/MeineProjekte" \
      /opt/shared/STEFAN/MICK-Migration/backups/projekte/
```

### Schritt 4: Image (OPTIONAL, wenn externe HDD)

**Nur wenn du externe Festplatte hast:**
```
Macrium Reflect → C: Drive Image
→ Externe HDD
→ Kompression: Hoch
→ 2-4 Stunden warten
→ Komplette Sicherheit!
```

---

## 📋 Checkliste: Was muss gesichert werden?

**Kritisch (MUSS!):**
```
□ User-Ordner (Documents, Desktop, Downloads)
□ Pictures / Videos / Music
□ SSH-Keys ✅ (bereits)
□ Git-Config ✅ (bereits)
□ VSCode-Settings ✅ (bereits)
□ Firefox-Profile (Bookmarks, Passwörter)
□ Thunderbird-Profile (E-Mails!)
□ Brave Sync-Code (25 Wörter!)
□ Entwicklungs-Projekte
□ SQL Server Datenbanken (falls wichtig)
```

**Wichtig (sollte!):**
```
□ VM-Images (VMware, VirtualBox)
□ DaVinci Resolve Projekte
□ GIMP/Blender/Audacity Projekte
□ Lizenzschlüssel-Liste
□ 2FA-Backup-Codes
```

**Optional (nice-to-have):**
```
□ Browser-Verlauf
□ Downloads (meist Installer)
□ Temp-Dateien (❌ nicht nötig)
□ Cache (❌ nicht nötig)
```

---

## 🚨 Wichtige Fragen an DICH:

**Beantworte diese, dann erstelle ich dir einen finalen Backup-Plan:**

1. **Hast du eine externe Festplatte (500GB+)?**
   - JA → Image + Extended Backup
   - NEIN → Nur Extended Backup

2. **Wo liegen deine Entwicklungs-Projekte?**
   - Pfad: _______________
   - Größe: _______________

3. **Nutzt du SQL Server 2014 aktiv?**
   - JA → Datenbanken sichern!
   - NEIN → Egal

4. **Hast du VM-Images?**
   - VMware: _______________
   - VirtualBox: _______________
   - Größe: _______________

5. **DaVinci Resolve Projekte wichtig?**
   - Wo: _______________
   - Anzahl: _______________

6. **Wie groß sind Pictures/Videos/Music?**
   - Pictures: _______________
   - Videos: _______________
   - Music: _______________

---

## ⚡ Quick-Start (wenn du NOW backupen willst)

**Minimaler Backup (30 Min):**
```bash
cd /opt/shared/STEFAN/MICK-Migration/scripts/
./extended-backup.sh
```

**Maximaler Backup (mit Image, 4h):**
```
1. Extended Backup ausführen (siehe oben)
2. Windows starten
3. Macrium Reflect öffnen
4. C: Drive → Create Image
5. Externe HDD wählen
6. Start
```

---

## 💬 Sag mir:

**Was möchtest du sichern?**
- Nur User-Daten? (Extended Backup)
- Komplettes C: Image? (Macrium)
- Beides? (Hybrid)

**Wo liegen deine wichtigen Projekte/Daten?**
→ Dann passe ich das Backup-Script an!

---

**MICK-Tipp:** 💡
Bei 95% vollem C: Drive würde ich BEIDES empfehlen:
1. Extended Backup (schnell, gezielt)
2. Image auf externe HDD (Safety-Net)

Dann bist du 200% sicher! 🔒
