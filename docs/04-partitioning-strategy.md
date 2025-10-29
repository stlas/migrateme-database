# 💾 Partitionierungs-Strategie für Pop!_OS

**Datum:** 2025-10-04
**System:** Lenovo Legion 5 (456GB Festplatte, C: 95% voll)
**Situation:** A: Drive bleibt erhalten, C: wird neu partitioniert

---

## 🎯 Deine Ausgangssituation

```
Aktuelle Windows-Partitionen:
┌─────────────────────────────────────┐
│ C: (System) - 456GB - 95% VOLL! ⚠️  │
│ A: (Daten)  - ??? GB - bleibt       │
└─────────────────────────────────────┘
```

**Frage:** Ist A: auf derselben oder separaten Festplatte?
- Separate Festplatte → A: ist automatisch safe
- Gleiche Festplatte → Vorsicht bei Partitionierung!

---

## 📊 Empfohlene Strategien

### Option 1: Clean-Install (EMPFOHLEN bei 95% voll!)

**Vorteil:**
- ✅ Maximaler Platz für Pop!_OS
- ✅ Frischer Start, keine Altlasten
- ✅ C: wird komplett neu formatiert
- ✅ A: bleibt unangetastet

**Partitions-Layout:**
```
┌──────────────────────────────────────────┐
│ EFI System Partition    512 MB  (FAT32) │
│ Recovery Partition      4 GB    (FAT32) │
│ / (Root)               50-80 GB (ext4)  │
│ /home                  Rest     (ext4)  │
│ Swap                   16-24 GB (swap)  │
└──────────────────────────────────────────┘
```

**Swap-Größe:**
- 16GB RAM → 16-24GB Swap (für Hibernate)
- Oder: Kein Swap, stattdessen Swapfile (flexibler)

---

### Option 2: Dual-Boot (Schwierig bei 95% voll!)

**Problem:** C: ist 95% voll!
- Partitionierung erfordert freien Platz
- Windows-Partition verkleinern schwierig
- Defragmentierung nötig (dauert Stunden!)

**Wenn du's trotzdem willst:**

**Schritt 1: Windows aufräumen**
```
1. Disk Cleanup ausführen
2. Windows.old löschen
3. Temp-Dateien löschen
4. Hibernation deaktivieren (powercfg -h off)
5. Defragmentieren (kann Stunden dauern!)
Ziel: Mindestens 100GB frei auf C:
```

**Schritt 2: Windows-Partition verkleinern**
```
diskmgmt.msc
→ C: rechtsklick → "Volume verkleinern"
→ 100.000 MB (≈100GB) freigeben
```

**Partitions-Layout Dual-Boot:**
```
┌──────────────────────────────────────────┐
│ Windows EFI             512 MB  (FAT32) │
│ Windows (C:)            ~356GB  (NTFS)  │
│ Pop!_OS EFI (shared)    ---             │
│ Pop!_OS Recovery        4 GB    (FAT32) │
│ Pop!_OS / (Root)        50 GB   (ext4)  │
│ Pop!_OS /home           30-40GB (ext4)  │
│ Swap                    16 GB   (swap)  │
│ A: (Daten)              bleibt          │
└──────────────────────────────────────────┘
```

---

## 🎨 Pop!_OS Installer-Optionen

### Automatische Partitionierung
```
┌─────────────────────────────────────┐
│ ○ Clean Install                     │ ← Löscht alles!
│ ○ Custom (Advanced)                 │ ← Manuelle Kontrolle
└─────────────────────────────────────┘
```

### Clean Install wählt:
- ✅ Automatisch: EFI, Recovery, Root, /home
- ✅ Verschlüsselung optional (LUKS)
- ✅ Kein Swap (nutzt Swapfile)

### Custom (Advanced):
- 🎯 Volle Kontrolle über Partitionen
- 🎯 A: Drive manuell ausschließen
- 🎯 Dual-Boot-Setup möglich

---

## 🔐 Verschlüsselung (LUKS)

**Pop!_OS bietet Full-Disk-Encryption:**
```
┌─────────────────────────────────────┐
│ ☑ Encrypt Disk (LUKS)               │
│   Password: ****************        │
└─────────────────────────────────────┘
```

**Vorteile:**
- ✅ Daten geschützt bei Diebstahl
- ✅ Password bei jedem Boot
- ✅ Minimal Performance-Impact (Hardware-AES)

**Nachteile:**
- ⚠️ Password vergessen = Daten weg!
- ⚠️ Recovery komplizierter
- ⚠️ Backup-Passwort gut aufbewahren!

**MICK-Empfehlung:** Ja, bei Laptop mit sensiblen Daten!

---

## 💾 Swap: Partition vs. Swapfile

### Swap-Partition (traditionell)
```
Größe: 16-24 GB
Vorteil: Hibernate möglich
Nachteil: Feste Größe
```

### Swapfile (Pop!_OS Standard)
```
Datei: /swap.img
Vorteil: Flexibel anpassbar
Nachteil: Hibernate komplizierter
```

**MICK-Empfehlung:**
- Desktop-Replacement: Swapfile reicht
- Oft im Akkubetrieb: Swap-Partition für Hibernate

---

## 🚨 WICHTIG: A: Drive schützen!

### Vor Installation:
1. **Festplatte identifizieren:**
   ```bash
   lsblk
   # Zeigt alle Laufwerke
   ```

2. **Während Installation:**
   - Custom Partitioning wählen
   - A: Drive NICHT anklicken!
   - Nur C: (alte Windows-Partition) formatieren

3. **A: später einbinden:**
   ```bash
   # Nach Installation
   sudo blkid  # UUID von A: finden
   sudo nano /etc/fstab
   # UUID=... /mnt/data ntfs defaults 0 0
   ```

---

## 📐 Konkrete Empfehlung für dich

**Basis:** C: hat ~456GB, 95% voll

### Variante A: Clean-Install (empfohlen!)
```
┌──────────────────────────────────────────┐
│ /dev/nvme0n1 (456GB - komplett neu)     │
├──────────────────────────────────────────┤
│ p1: EFI             512 MB   (FAT32)    │
│ p2: Recovery        4 GB     (FAT32)    │
│ p3: /               80 GB    (ext4)     │ ← System + Apps
│ p4: /home           372 GB   (ext4)     │ ← Deine Daten
│ Swapfile            16 GB    (in /home) │
└──────────────────────────────────────────┘
```

**Warum kein /home-Swap?**
Pop!_OS nutzt standardmäßig ein Swapfile in /home, nicht Partition.

**Warum so viel /home?**
- C: war 95% voll → Du brauchst Platz!
- /home = Dokumente, Downloads, VMs, Docker, etc.
- System (/) braucht nur 50-80GB

---

### Variante B: Dual-Boot (nur wenn nötig!)
```
┌──────────────────────────────────────────┐
│ /dev/nvme0n1 (456GB - geteilt)           │
├──────────────────────────────────────────┤
│ Windows EFI         512 MB   (FAT32)    │
│ Windows C:          300 GB   (NTFS)     │ ← Verkleinert!
│ Pop!_OS Recovery    4 GB     (FAT32)    │
│ Pop!_OS /           50 GB    (ext4)     │
│ Pop!_OS /home       86 GB    (ext4)     │
│ Swap                16 GB    (swap)     │
└──────────────────────────────────────────┘
```

**Problem:** Windows-Partition von 456GB auf 300GB verkleinern bei 95% Belegung ist **sehr riskant**!

---

## 🎯 Installation Steps (Clean-Install)

### Im Pop!_OS Installer:

**Schritt 1: Language & Keyboard**
- Deutsch auswählen

**Schritt 2: Installation Type**
```
○ Clean Install  ← DAS wählen!
○ Custom
```

**Schritt 3: Disk auswählen**
```
☑ /dev/nvme0n1 (456GB)
  ⚠️ All data will be erased!
```

**Schritt 4: Verschlüsselung (optional)**
```
☐ Encrypt disk (LUKS)
```

**Schritt 5: User erstellen**
```
Name: stlas
Computer: legion5-popos
Password: ***
```

**Schritt 6: INSTALL!**

---

## 📋 Partitionierungs-Checkliste

```
□ Backup erstellt (MICK hat 583MB gesichert)
□ A: Drive ist auf separater Festplatte ODER
□ A: Drive wird manuell ausgeschlossen
□ Entscheidung: Clean-Install vs. Dual-Boot
□ Verschlüsselung: Ja/Nein
□ Swap: Partition (Hibernate) oder Swapfile (Standard)
□ Wichtige Windows-Daten nochmal gecheckt
```

---

## ✅ Nach der Installation

### A: Drive einbinden:
```bash
# A: Drive finden
sudo fdisk -l

# Mountpoint erstellen
sudo mkdir /mnt/data

# Temporär mounten (zum Testen)
sudo mount /dev/sdX1 /mnt/data

# Dauerhaft in /etc/fstab
sudo blkid  # UUID kopieren
sudo nano /etc/fstab
# UUID=XXX /mnt/data ntfs-3g defaults 0 0
```

---

**MICK-Tipp:** 💡
Bei 95% vollem C: Drive ist **Clean-Install die beste Wahl**! Du gewinnst:
- Frischen Start ohne Windows-Müll
- Maximalen Platz für Linux
- Keine Partitionierungs-Kopfschmerzen
- Schnelleres System

Dual-Boot lohnt nur wenn:
- Du spezielle Windows-Software brauchst
- Spiele die nur auf Windows laufen
- Bereit bist, Stunden für Defragmentierung zu investieren

**A: Drive bleibt in BEIDEN Fällen sicher!** 🔒
