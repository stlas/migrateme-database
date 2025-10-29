# 💾 Bootfähigen USB-Stick erstellen (Windows)

**Datum:** 2025-10-04
**Voraussetzung:** Pop!_OS NVIDIA ISO heruntergeladen
**Benötigt:** USB-Stick (mindestens 4GB, besser 8GB)

---

## ⚠️ WICHTIG: Daten sichern!

**ALLE Daten auf dem USB-Stick werden gelöscht!**
- Vorher wichtige Dateien vom Stick sichern
- Nach dem Erstellen ist der Stick nur für Pop!_OS bootfähig

---

## 🛠️ Methode 1: Rufus (Empfohlen!)

### Schritt 1: Rufus herunterladen
```
https://rufus.ie/
```
- Version: Rufus 4.x (aktuell)
- Portable Version: Keine Installation nötig
- Größe: ~1.4 MB

### Schritt 2: USB-Stick einstecken
- Mindestens 4GB (besser 8GB)
- USB 3.0 für schnelleres Booten empfohlen

### Schritt 3: Rufus starten
**Als Administrator ausführen** (Rechtsklick → "Als Administrator ausführen")

### Schritt 4: Rufus-Einstellungen

```
┌─────────────────────────────────────┐
│ Laufwerk:           [Dein USB-Stick]│
│ Boot-Auswahl:       [SELECT]        │ ← Pop!_OS ISO auswählen
│ Partitionsschema:   GPT             │
│ Zielsystem:         UEFI            │
│ Dateisystem:        FAT32           │
│ Clustergröße:       Standard        │
└─────────────────────────────────────┘
```

**Wichtig für Legion 5:**
- ✅ GPT (nicht MBR!)
- ✅ UEFI (nicht BIOS/CSM!)

### Schritt 5: ISO-Modus wählen
Rufus fragt nach:
```
┌──────────────────────────────────────┐
│ ISO Image Modus (empfohlen)          │
│ DD Image Modus                       │
└──────────────────────────────────────┘
```
**→ ISO Image Modus wählen** ✅

### Schritt 6: STARTEN
- Button "STARTEN" klicken
- Warnung bestätigen (Daten werden gelöscht!)
- Dauer: 5-15 Minuten je nach USB-Geschwindigkeit

### Schritt 7: Fertig!
```
✅ Status: BEREIT
```
USB-Stick **NICHT** formatieren, wenn Windows das vorschlägt!

---

## 🛠️ Methode 2: Balena Etcher (Alternative)

### Schritt 1: Etcher herunterladen
```
https://etcher.balena.io/
```
- Einfacher als Rufus
- Automatische Einstellungen

### Schritt 2: Etcher starten
1. **Flash from file** → Pop!_OS ISO auswählen
2. **Select target** → USB-Stick wählen
3. **Flash!** → Starten

### Schritt 3: Warten
- Fortschrittsbalken beobachten
- Automatische Verifikation
- Fertig!

---

## 🔍 Verifikation

### USB-Stick überprüfen:
1. **Windows Explorer** → USB-Stick öffnen
2. Dateien sollten sichtbar sein:
   ```
   /casper/
   /EFI/
   /boot/
   vmlinuz
   initrd
   ```

### Boot-Test (optional):
- PC neu starten
- Boot-Menü öffnen (F12 beim Legion 5)
- USB-Stick sollte als Boot-Option erscheinen
- **NICHT** installieren, nur testen ob Boot-Menü kommt

---

## 🎯 Legion 5 spezifisch

### Boot-Menü öffnen:
```
F12 (beim Lenovo-Logo drücken)
```

### BIOS öffnen (falls nötig):
```
F2 oder Fn+F2 (beim Lenovo-Logo)
```

### Secure Boot:
- Kann meist aktiviert bleiben
- Pop!_OS unterstützt Secure Boot
- Falls Probleme: Im BIOS deaktivieren

---

## ⚠️ Troubleshooting

### "USB-Stick wird nicht erkannt"
1. USB-Stick in anderen Port stecken
2. USB 2.0 Port probieren (manchmal stabiler)
3. Anderen USB-Stick verwenden

### "Boot-Menü zeigt USB nicht"
1. Im BIOS: USB Boot aktivieren
2. Im BIOS: Fast Boot deaktivieren
3. Im BIOS: Secure Boot deaktivieren (testweise)

### "Rufus hängt bei 'Writing'..."
1. Als Administrator ausführen?
2. Antivirus temporär deaktivieren
3. USB-Stick defekt? → Anderen probieren

---

## 📋 Checkliste

```
□ USB-Stick (mind. 4GB) organisiert
□ Pop!_OS ISO heruntergeladen
□ SHA256-Checksumme geprüft
□ Rufus/Etcher heruntergeladen
□ Wichtige USB-Daten gesichert
□ Bootfähigen USB erstellt
□ USB-Stick verifiziert (Dateien sichtbar)
```

---

## ✅ Nächste Schritte

Nach erfolgreichem USB-Stick:
1. BIOS-Einstellungen vorbereiten
2. Partitionierungs-Strategie festlegen
3. Backup nochmal checken
4. Installation durchführen!

---

**MICK-Tipp:** 💡
Behalte den USB-Stick auch nach der Installation! Er ist dein Rettungs-Medium falls mal was schiefgeht. Du kannst damit immer in den Live-Modus booten und Probleme beheben.
