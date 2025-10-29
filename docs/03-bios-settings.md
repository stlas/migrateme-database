# ⚙️ BIOS/UEFI Einstellungen - Lenovo Legion 5

**Datum:** 2025-10-04
**Laptop:** Lenovo Legion 5 (i7-10750H, RTX 2060)
**Ziel:** Pop!_OS Installation vorbereiten

---

## 🔑 Zugriff aufs BIOS

### Beim Booten:
```
F2 oder Fn+F2
```
**Drücken sobald das Lenovo-Logo erscheint!**

### Alternative: Windows-Zugriff
```
Einstellungen → Update & Sicherheit → Wiederherstellung
→ "Erweiterter Start" → Jetzt neu starten
→ Problembehandlung → Erweiterte Optionen → UEFI-Firmwareeinstellungen
```

---

## ✅ Empfohlene BIOS-Einstellungen

### 1. Boot-Modus
```
┌────────────────────────────────────┐
│ Boot Mode:        UEFI             │ ✅
│ (NICHT Legacy/CSM!)                │
└────────────────────────────────────┘
```
**Warum:** Pop!_OS nutzt GPT-Partitionen (UEFI erforderlich)

### 2. Secure Boot
```
┌────────────────────────────────────┐
│ Secure Boot:      Enabled          │ ✅
└────────────────────────────────────┘
```
**Warum:** Pop!_OS unterstützt Secure Boot seit 22.04
**Falls Probleme:** Kann testweise deaktiviert werden

### 3. Fast Boot / Quick Boot
```
┌────────────────────────────────────┐
│ Fast Boot:        Disabled         │ ✅
└────────────────────────────────────┘
```
**Warum:** Bessere USB-Stick-Erkennung beim Booten

### 4. Boot-Reihenfolge
```
┌────────────────────────────────────┐
│ 1. USB HDD                         │
│ 2. Windows Boot Manager            │
│ 3. Festplatte                      │
└────────────────────────────────────┘
```
**Für Installation:** USB an erster Stelle
**Nach Installation:** Kann wieder geändert werden

### 5. Intel Virtualization (VT-x/VT-d)
```
┌────────────────────────────────────┐
│ Intel VT-x:       Enabled          │ ✅
│ Intel VT-d:       Enabled          │ ✅
└────────────────────────────────────┘
```
**Warum:** Für Docker, VMs, WSL-Ersatz später

### 6. SATA Mode
```
┌────────────────────────────────────┐
│ SATA Mode:        AHCI             │ ✅
│ (NICHT RAID/RST!)                  │
└────────────────────────────────────┘
```
**Warum:** Linux braucht AHCI-Modus für NVMe/SSD-Zugriff

---

## 🎮 Legion 5 spezifische Features

### Hybrid Mode (iGPU + dGPU)
```
┌────────────────────────────────────┐
│ Graphics Mode:    Hybrid           │ ✅ Empfohlen
│                   (oder Discrete)  │
└────────────────────────────────────┘
```
**Hybrid Mode:**
- ✅ Batterie-Laufzeit besser (Intel iGPU + RTX 2060)
- ✅ Automatisches GPU-Switching
- Pop!_OS unterstützt das nativ!

**Discrete Mode:**
- Nur RTX 2060 aktiv
- Mehr Power, weniger Akkulaufzeit
- Gut für Desktop-Replacement

### Conservation Mode
```
┌────────────────────────────────────┐
│ Conservation Mode: Disabled        │
└────────────────────────────────────┘
```
**Nur aktivieren wenn Laptop 24/7 am Strom hängt**

---

## 🔒 Dual-Boot vs. Clean-Install

### Option A: Clean-Install (Empfohlen!)
**Vorteile:**
- ✅ C: ist 95% voll → Mehr Platz
- ✅ Frischer Start
- ✅ Keine Windows-Altlasten
- ✅ A: bleibt erhalten

**BIOS:**
- Secure Boot: Enabled
- Boot Order: USB → Festplatte

### Option B: Dual-Boot (Windows behalten)
**Vorteile:**
- Windows als Fallback
- Spiele die nur auf Windows laufen

**BIOS:**
- Secure Boot: Enabled (beide OS unterstützen es)
- Boot Order: USB → Windows Boot Manager

**Partitionierung:**
- C: verkleinern (schwierig bei 95% voll!)
- 50-100GB für Pop!_OS
- GRUB/systemd-boot für Boot-Auswahl

---

## 📋 BIOS-Check vor Installation

```
□ UEFI Mode aktiviert (kein Legacy!)
□ Secure Boot enabled (oder disabled für Tests)
□ Fast Boot disabled
□ USB Boot enabled
□ Boot Order: USB an erster Stelle
□ SATA Mode: AHCI
□ Virtualization (VT-x/VT-d) enabled
□ Graphics Mode: Hybrid (empfohlen)
```

---

## 🚨 Häufige Probleme

### Problem: "USB-Stick wird nicht im Boot-Menü angezeigt"
**Lösung:**
1. Fast Boot deaktivieren
2. USB Legacy Support aktivieren
3. Anderen USB-Port probieren (USB 2.0!)

### Problem: "Secure Boot verhindert Boot"
**Lösung:**
1. Pop!_OS sollte funktionieren mit Secure Boot
2. Testweise deaktivieren
3. Nach Installation wieder aktivieren

### Problem: "Festplatte nicht erkannt während Installation"
**Lösung:**
1. SATA Mode von RAID/RST auf AHCI umstellen
2. ⚠️ **VORSICHT:** Kann Windows unbootbar machen!
3. Bei Dual-Boot vorher in Windows Safe Mode aktivieren

---

## 🔧 Boot-Menü (F12)

### Temporär von USB booten:
```
1. Beim Lenovo-Logo: F12 drücken
2. USB-Stick auswählen
3. Enter
```

**Vorteil:** BIOS Boot-Order bleibt unverändert
**Nachteil:** Muss bei jedem Boot-Test wiederholt werden

---

## ✅ BIOS-Einstellungen speichern

```
F10 → Save and Exit
```

**Oder:**
- "Exit" Tab
- "Save Changes and Exit"
- "Yes" bestätigen

---

## 🎯 Nach der Installation

### BIOS Boot-Order ändern:
```
1. Pop!_OS Boot Manager (oder systemd-boot)
2. Windows Boot Manager (falls Dual-Boot)
3. Festplatte
```

### Secure Boot:
- Sollte aktiviert bleiben können
- Pop!_OS ist signiert

---

**MICK-Tipp:** 💡
Der Legion 5 ist Linux-freundlich! Lenovo hat keine komischen Hardware-Sperren. NVIDIA-Treiber sind dank Pop!_OS NVIDIA-ISO kein Problem. Hybrid Graphics funktioniert out-of-the-box!

**WICHTIG bei 95% vollem C: Drive:**
Wenn du Clean-Install machst, sichere ALLES was wichtig ist! Das Backup hat zwar Configs, aber checke nochmal:
- Browser-Bookmarks exportiert?
- Spiele-Savegames gesichert?
- Lizenzschlüssel notiert?
