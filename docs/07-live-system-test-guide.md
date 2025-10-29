# 🧪 Pop!_OS Live-System Test Guide

**Datum:** 2025-10-04
**System:** Lenovo Legion 5 (RTX 2060, i7-10750H, 16GB RAM)
**Ziel:** Hardware-Kompatibilität testen OHNE Installation

---

## 🎯 Warum Live-System testen?

**WICHTIG: Nichts wird installiert!**
```
✅ Hardware-Kompatibilität checken
✅ NVIDIA RTX 2060 testen
✅ WiFi/Bluetooth prüfen
✅ Touchpad/Keyboard testen
✅ Display-Auflösung checken
✅ A: Drive identifizieren (WICHTIG!)
✅ Performance-Eindruck gewinnen
✅ Jederzeit abbrechen möglich
```

**Deine Daten bleiben SICHER!**
- Nichts wird auf Festplatte geschrieben
- A: Drive bleibt unangetastet
- C: Drive bleibt unangetastet
- Bei Neustart: Windows wieder normal

---

## 🚀 Schritt-für-Schritt Anleitung

### Phase 1: Boot vom USB-Stick

**1. USB-Stick einstecken**
```
→ In USB 3.0 Port (blau)
→ Linke oder rechte Seite des Legion 5
```

**2. Neustart & Boot-Menü**
```
1. Windows herunterfahren (NICHT Neustart!)
2. Einschalten
3. SOFORT F12 drücken (mehrmals!)
   → Beim Lenovo-Logo
   → Nicht zu früh, nicht zu spät
```

**3. USB-Stick auswählen**
```
Boot-Menü zeigt:
┌────────────────────────────────────┐
│ Boot Menu                          │
├────────────────────────────────────┤
│ • Windows Boot Manager             │
│ • USB HDD: USB-STICK-NAME          │ ← DAS wählen!
│ • NVMe Drive                       │
└────────────────────────────────────┘

→ Pfeiltasten: USB HDD auswählen
→ Enter drücken
```

**4. Pop!_OS Boot-Screen**
```
Pop!_OS Logo erscheint
→ Warten (20-40 Sekunden)
→ "Try or Install Pop!_OS" auswählen
→ Enter
```

---

### Phase 2: Live-System startet

**Was du siehst:**
```
1. Schwarzer Bildschirm (normal!)
2. Pop!_OS Logo
3. Desktop erscheint 🎉
```

**Desktop-Elemente:**
```
✅ Hintergrund-Bild (Pop!_OS)
✅ Top-Bar (Uhrzeit, Lautstärke, etc.)
✅ Dock links (Activities)
✅ Icon: "Install Pop!_OS" (NICHT anklicken!)
```

---

### Phase 3: Hardware-Tests

**🖥️ Test 1: Display & Auflösung**
```
□ Auflösung korrekt? (1920x1080 erwartet)
□ Schrift lesbar?
□ Farben OK?

Prüfen:
Settings → Displays
→ Resolution sollte korrekt erkannt sein
```

**⌨️ Test 2: Tastatur**
```
□ Terminal öffnen: Ctrl + Alt + T
□ Tippe: echo "Hallo MICK"
□ Enter
→ Sollte funktionieren!

□ Teste Umlaute: ä ö ü ß
□ Teste Fn-Tasten:
   - F1/F2: Helligkeit
   - F3: Flugmodus (WiFi)
   - F10/F11/F12: Lautstärke
```

**🖱️ Test 3: Touchpad**
```
□ Mauszeiger bewegen
□ Klick (Tap)
□ Rechtsklick (2-Finger-Tap)
□ Scrollen (2-Finger-Wisch)
□ Zoom (Pinch)
```

**📡 Test 4: WiFi**
```
1. Top-Bar → WiFi-Symbol klicken
2. Dein WLAN auswählen
3. Passwort eingeben
4. Verbinden

□ WiFi verbunden?
□ Internet funktioniert?

Test:
Firefox öffnen → www.google.com
```

**🔊 Test 5: Audio**
```
Settings → Sound
□ Output Device: Lautsprecher erkannt?
□ Test-Sound abspielen
□ Lautstärke regelbar?

Optional: YouTube-Video testen
```

**🎮 Test 6: NVIDIA RTX 2060 (WICHTIG!)**
```
Terminal öffnen (Ctrl + Alt + T)

Befehl eingeben:
nvidia-smi

Erwartete Ausgabe:
┌─────────────────────────────────────────┐
│ NVIDIA-SMI 561.09                       │
│ Driver Version: 561.09                  │
│                                          │
│ GPU Name:  NVIDIA GeForce RTX 2060      │
│ Memory:    6144 MiB                     │
│ Temp:      ~50-60°C                     │
└─────────────────────────────────────────┘

✅ GPU erkannt?
✅ Treiber geladen?
✅ Temperatur OK?
```

**🔋 Test 7: Akku & Power**
```
Top-Bar → Batterie-Symbol

□ Akku-Status angezeigt?
□ Prozentzahl korrekt?
□ Netzteil erkannt wenn angeschlossen?
```

**🎥 Test 8: Webcam (optional)**
```
Cheese App öffnen (Suche: "Cheese")
□ Webcam funktioniert?
□ Bild OK?
```

---

### Phase 4: A: Drive identifizieren (KRITISCH!)

**Terminal öffnen:**
```bash
Ctrl + Alt + T
```

**Befehl 1: Alle Festplatten anzeigen**
```bash
sudo fdisk -l
```

**Erwartete Ausgabe (Beispiel):**
```
Disk /dev/nvme0n1: 456 GiB
├── /dev/nvme0n1p1   EFI System (512M)
├── /dev/nvme0n1p2   Microsoft reserved (16M)
├── /dev/nvme0n1p3   Windows (C:) (400G)
└── /dev/nvme0n1p4   Recovery (500M)

Disk /dev/sda: 2 TiB
└── /dev/sda1   NTFS (A: Drive!) (2TB)
```

**WICHTIG: A: Drive MERKEN!**
```
□ Ist A: auf separater Festplatte? (/dev/sda)
□ Oder auf gleicher wie C:? (/dev/nvme0n1p5)

→ Notieren! Brauchst du bei Installation!
```

**Befehl 2: Festplatten-Details**
```bash
lsblk -f
```

**Ausgabe-Beispiel:**
```
NAME        FSTYPE  LABEL       SIZE
nvme0n1                         456G
├─nvme0n1p1 vfat    EFI         512M
├─nvme0n1p2                      16M
├─nvme0n1p3 ntfs    Windows     400G  ← C: Drive
└─nvme0n1p4 ntfs    RECOVERY    500M

sda                               2T
└─sda1      ntfs    DATA          2T  ← A: Drive! ✅
```

**📝 NOTIEREN:**
```
A: Drive ist:
□ /dev/sda1 (separate Festplatte) → SAFE!
□ /dev/nvme0n1pX (gleiche wie C:) → Vorsicht bei Install!

Label: _______________
Größe: _______________
Typ:   _______________
```

---

### Phase 5: Performance-Check

**Test 1: System-Geschwindigkeit**
```
□ Desktop flüssig?
□ Fenster öffnen/schließen smooth?
□ App-Start schnell?
```

**Test 2: Firefox**
```
1. Firefox öffnen
2. YouTube Video (1080p) abspielen
□ Ruckelt es?
□ Ton synchron?
```

**Test 3: Dateien browsen (NICHT schreiben!)**
```
Files App öffnen
→ "Other Locations"
→ Windows-Partitionen sollten sichtbar sein

⚠️  NICHT öffnen!
⚠️  NICHT schreiben!
⚠️  NUR schauen ob erkannt!
```

---

### Phase 6: Was NICHT tun!

**❌ NICHT:**
```
❌ "Install Pop!_OS" anklicken (außer du willst installieren!)
❌ Auf C: oder A: Drive schreiben
❌ Partitionen ändern
❌ System-Updates installieren
❌ Passwörter eingeben (kein Sync!)
❌ Wichtige Dateien öffnen
```

**✅ OK:**
```
✅ Herumspielen
✅ Apps starten
✅ Settings anschauen
✅ Terminal-Befehle ausführen
✅ WiFi verbinden
✅ Browser nutzen
✅ Hardware testen
```

---

### Phase 7: Live-System beenden

**Wenn du fertig bist:**

**Option 1: Neustart zu Windows**
```
1. Top-Bar → Power-Symbol
2. "Restart"
3. USB-Stick ENTFERNEN (wenn aufgefordert)
4. Enter
→ Windows bootet wieder normal ✅
```

**Option 2: Herunterfahren**
```
1. Top-Bar → Power-Symbol
2. "Power Off"
3. USB-Stick drin lassen für nächsten Test
```

**Option 3: Direkt installieren (wenn alles OK)**
```
1. Desktop → "Install Pop!_OS" Icon
2. Installations-Assistent folgen
→ Siehe docs/00-installation-checklist.md
```

---

## ✅ Test-Checkliste

**Hardware-Kompatibilität:**
```
□ Display funktioniert (Auflösung OK)
□ Tastatur funktioniert (inkl. Fn-Tasten)
□ Touchpad funktioniert (Gesten OK)
□ WiFi funktioniert
□ Bluetooth erkannt (optional testen)
□ Audio funktioniert (Lautsprecher + Mikro)
□ Webcam funktioniert
□ USB-Ports funktionieren
□ Akku wird erkannt
□ Netzteil wird erkannt
```

**NVIDIA-Spezifisch:**
```
□ nvidia-smi zeigt GPU (RTX 2060)
□ Treiber Version: 561.09 (oder höher)
□ Temperatur OK (~50-60°C im Idle)
□ Keine Fehler in nvidia-smi
```

**Festplatten:**
```
□ C: Drive identifiziert (/dev/nvme0n1p3)
□ A: Drive identifiziert (/dev/_____)
□ A: ist separate Festplatte: JA / NEIN
□ Alle Partitionen erkannt
```

**Performance:**
```
□ System fühlt sich schnell an
□ Desktop flüssig (60 FPS gefühlt)
□ Firefox läuft gut
□ YouTube 1080p ohne Ruckler
□ Keine Lags beim Tippen
```

---

## 🚨 Häufige Probleme

### Problem: "Boot-Menü zeigt keinen USB"
```
Lösung:
1. USB-Stick in anderen Port stecken
2. F12 nochmal probieren
3. Im BIOS: USB Boot enabled?
4. USB-Stick defekt? → Anderen probieren
```

### Problem: "Schwarzer Bildschirm nach Boot"
```
Lösung:
1. Warten (kann 1-2 Minuten dauern)
2. Taste drücken (Bildschirm-Schoner?)
3. Wenn nichts: Neustart und nochmal
```

### Problem: "nvidia-smi: command not found"
```
⚠️  FALSCHE ISO!
Du hast Intel/AMD ISO statt NVIDIA!

Lösung:
1. Richtige ISO runterladen:
   pop-os_22.04_amd64_nvidia_*.iso
2. USB-Stick neu erstellen
```

### Problem: "WiFi wird nicht erkannt"
```
Selten bei Legion 5, aber möglich:

Temporäre Lösung:
1. USB-Ethernet-Adapter nutzen
2. Oder: Handy-Hotspot via USB
```

### Problem: "Touchpad reagiert nicht"
```
Lösung:
1. USB-Maus anschließen (zum Testen)
2. Settings → Mouse & Touchpad → Touchpad aktivieren
3. Bei Legion 5 sollte es out-of-box funktionieren
```

---

## 📊 Nach dem Test

### Alles funktioniert? ✅
```
→ Bereit für Installation!
→ Siehe: docs/00-installation-checklist.md
→ Entscheide: Clean-Install oder Dual-Boot
```

### Probleme gefunden? ⚠️
```
→ Notiere was nicht funktioniert
→ Google: "Pop!_OS Legion 5 [Problem]"
→ Frag MICK (ich bin für dich da!)
→ RASSELBANDE kann helfen:
   - CODE: Hardware-Troubleshooting
   - MONITOR: System-Checks
```

### Unsicher? 🤔
```
→ Live-System nochmal testen
→ Fragen sammeln
→ Kein Stress - nichts überstürzen!
```

---

## 💡 MICK-Tipps

**Tipp 1: A: Drive identifizieren ist KRITISCH!**
```
Unbedingt checken ob separate Festplatte!
Wenn separate → 100% sicher bei Clean-Install
Wenn gleiche → Bei Install NICHT auswählen!
```

**Tipp 2: NVIDIA-Check ist wichtig**
```
nvidia-smi MUSS funktionieren!
Wenn nicht → Falsche ISO oder Hardware-Problem
Pop!_OS NVIDIA-ISO hat Treiber vorinstalliert
```

**Tipp 3: Keine Angst vor Live-System**
```
Du kannst NICHTS kaputt machen!
Alles läuft nur im RAM
Bei Neustart: Windows ist wieder da
Perfekt zum Experimentieren!
```

**Tipp 4: Screenshots machen**
```
Screenshot-Tool: Druck-Taste
Speichert in ~/Pictures
Hilfreich für:
- nvidia-smi Ausgabe
- fdisk -l Ausgabe (A: Drive!)
- Probleme dokumentieren
```

---

**Viel Erfolg beim Testen!** 🚀

Berichte mir:
- Funktioniert NVIDIA?
- Wo ist A: Drive? (separate Festplatte?)
- Alles läuft smooth?

Dann erstelle ich den finalen Installations-Plan! 🎯

---

**MICK - Migrations-Assistent**
*"Ich begleite dich bei jedem Schritt!"*
