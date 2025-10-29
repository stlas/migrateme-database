# 🚀 Stefan's Custom Multi-Boot Setup

**Erstellt für:** Stefan
**Von:** MICK
**Datum:** 2025-10-14
**Setup:** Pop!_OS + CachyOS + Distrobox + BTRFS + Shared /home

---

## 🎯 DEIN GEWÄHLTES SETUP

**Anforderungen:**
- ✅ Pop!_OS Partition (Hauptsystem)
- ✅ CachyOS Partition (Performance-Testing)
- ✅ Distrobox auf beiden (für Kali, etc.)
- ✅ Shared /home (Daten überall gleich)
- ✅ BTRFS für flexible Größenanpassung
- ✅ Einfache Größenänderung (besonders /home)

**Das ist BRILLANT!** 🌟

Beste Features aus allen Strategien kombiniert!

---

## 💎 OPTIMALES PARTITIONIERUNGS-SCHEMA

### BTRFS-basiertes Hybrid-Setup:

```
/dev/nvme0n1 (500GB SSD)

├── /dev/nvme0n1p1  EFI System Partition          1 GB    (FAT32)
├── /dev/nvme0n1p2  Swap                         16 GB    (swap)
├── /dev/nvme0n1p3  Pop!_OS Root                100 GB    (ext4)
├── /dev/nvme0n1p4  CachyOS Root                100 GB    (ext4)
└── /dev/nvme0n1p5  BTRFS Pool                  283 GB    (BTRFS!)
    ├── @home        (Subvolume - shared!)     ~250 GB
    ├── @snapshots   (Subvolume - Backups)      ~20 GB
    └── @containers  (Subvolume - Distrobox)    ~13 GB
```

**Warum dieses Setup?**

1. **Pop!_OS & CachyOS auf ext4:**
   - Root-Partitionen = klassisch & stabil
   - Keine BTRFS-Komplexität beim Boot
   - Einfachere Wiederherstellung bei Problemen

2. **Shared /home auf BTRFS:**
   - ✅ Flexible Größenanpassung (wächst/schrumpft!)
   - ✅ Snapshots von /home (vor wichtigen Änderungen)
   - ✅ Subvolumes für verschiedene Zwecke
   - ✅ Von beiden Distros gemounted

3. **BTRFS Subvolumes:**
   - `@home`: Deine Daten (shared zwischen Pop!_OS & CachyOS)
   - `@snapshots`: Automatische Backups
   - `@containers`: Distrobox-Container-Storage

---

## 🔧 INSTALLATION SCHRITT-FÜR-SCHRITT

### Phase 1: Partitionierung vorbereiten

**Von Pop!_OS Live-USB:**

```bash
# GParted starten
sudo gparted

# Partitionen erstellen:
1. /dev/nvme0n1p1: 1GB, FAT32, Label: "EFI", Flag: boot,esp
2. /dev/nvme0n1p2: 16GB, linux-swap, Label: "Swap"
3. /dev/nvme0n1p3: 100GB, ext4, Label: "PopOS-Root"
4. /dev/nvme0n1p4: 100GB, ext4, Label: "CachyOS-Root"
5. /dev/nvme0n1p5: 283GB, BTRFS, Label: "Shared-Data"

# Apply!
```

### Phase 2: BTRFS Subvolumes erstellen

```bash
# BTRFS-Partition mounten
sudo mkdir /mnt/btrfs
sudo mount /dev/nvme0n1p5 /mnt/btrfs

# Subvolumes erstellen
sudo btrfs subvolume create /mnt/btrfs/@home
sudo btrfs subvolume create /mnt/btrfs/@snapshots
sudo btrfs subvolume create /mnt/btrfs/@containers

# Permissions setzen
sudo chmod 755 /mnt/btrfs/@home
sudo chmod 700 /mnt/btrfs/@snapshots
sudo chmod 755 /mnt/btrfs/@containers

# Unmount
sudo umount /mnt/btrfs
```

### Phase 3: Pop!_OS installieren

```bash
# Pop!_OS Installer starten
# "Custom (Advanced)" wählen

# Partitionen zuweisen:
- /dev/nvme0n1p1: Use as EFI (NICHT formatieren wenn schon FAT32!)
- /dev/nvme0n1p2: Use as Swap
- /dev/nvme0n1p3: Use as ext4, Mount as /
- /dev/nvme0n1p5: ÜBERSPRINGEN! (Machen wir manuell)

# Installation durchführen
# NICHT neu starten!
```

### Phase 4: Pop!_OS /home auf BTRFS umbiegen

```bash
# Nach Installation, vor Reboot:
# Ins installierte System chrooten

# Terminal öffnen (Strg+Alt+T)
sudo mount /dev/nvme0n1p3 /mnt
sudo mount /dev/nvme0n1p1 /mnt/boot/efi

# Ins System wechseln
sudo arch-chroot /mnt

# BTRFS @home mounten
mkdir -p /home
mount -o subvol=@home /dev/nvme0n1p5 /home

# fstab anpassen
nano /etc/fstab

# Hinzufügen:
# BTRFS /home
UUID=<UUID-von-nvme0n1p5>  /home  btrfs  subvol=@home,defaults,compress=zstd  0  0

# UUID herausfinden:
blkid /dev/nvme0n1p5

# Exit chroot
exit

# Unmount
sudo umount /mnt/boot/efi
sudo umount /mnt

# Reboot
sudo reboot
```

**UUID-Beispiel:**
```bash
# blkid /dev/nvme0n1p5 gibt z.B.:
/dev/nvme0n1p5: UUID="a1b2c3d4-..." TYPE="btrfs"

# In fstab dann:
UUID=a1b2c3d4-...  /home  btrfs  subvol=@home,defaults,compress=zstd  0  0
```

### Phase 5: Pop!_OS Post-Installation

```bash
# Nach Reboot in Pop!_OS:

# Prüfen ob /home auf BTRFS ist
mount | grep home
# Sollte zeigen: /dev/nvme0n1p5 on /home type btrfs (subvol=@home)

# BTRFS-Tools installieren
sudo apt update
sudo apt install btrfs-progs

# Snapshots-Verzeichnis mounten
sudo mkdir /snapshots
sudo mount -o subvol=@snapshots /dev/nvme0n1p5 /snapshots

# In fstab eintragen
echo "UUID=<UUID>  /snapshots  btrfs  subvol=@snapshots,defaults  0  0" | sudo tee -a /etc/fstab

# Container-Storage mounten (für Distrobox)
sudo mkdir -p /var/lib/distrobox
sudo mount -o subvol=@containers /dev/nvme0n1p5 /var/lib/distrobox
echo "UUID=<UUID>  /var/lib/distrobox  btrfs  subvol=@containers,defaults  0  0" | sudo tee -a /etc/fstab
```

### Phase 6: CachyOS installieren

```bash
# CachyOS Live-USB booten
# Manual Partitioning wählen

# Partitionen zuweisen:
- /dev/nvme0n1p1: Mount as /boot/efi (NICHT formatieren!)
- /dev/nvme0n1p2: Use as Swap (NICHT formatieren!)
- /dev/nvme0n1p4: Format as ext4, Mount as /
- /dev/nvme0n1p5: Mount as /home (Custom mount options!)

# Custom Mount Options für nvme0n1p5:
Mount point: /home
Filesystem: BTRFS
Options: subvol=@home,defaults,compress=zstd
Format: NO! (wichtig!)

# Installation durchführen
# GRUB sollte Pop!_OS automatisch finden
```

### Phase 7: CachyOS Post-Installation

```bash
# Nach CachyOS-Installation, in CachyOS booten:

# Prüfen ob /home shared ist
ls -la ~/
# Du solltest DEINE Dateien von Pop!_OS sehen!

# Snapshots mounten (gleich wie Pop!_OS)
sudo mkdir /snapshots
sudo mount -o subvol=@snapshots /dev/nvme0n1p5 /snapshots

# fstab anpassen
sudo nano /etc/fstab
# Hinzufügen (UUID von blkid /dev/nvme0n1p5):
UUID=<UUID>  /snapshots  btrfs  subvol=@snapshots,defaults  0  0

# Container-Storage (für Distrobox)
sudo mkdir -p /var/lib/distrobox
sudo mount -o subvol=@containers /dev/nvme0n1p5 /var/lib/distrobox
echo "UUID=<UUID>  /var/lib/distrobox  btrfs  subvol=@containers,defaults  0  0" | sudo tee -a /etc/fstab
```

---

## 📦 DISTROBOX SETUP

### Auf Pop!_OS:

```bash
# Distrobox installieren
sudo apt install distrobox podman

# Kali Linux Container erstellen
distrobox create --name kali --image docker.io/kalilinux/kali-rolling:latest

# Kali betreten
distrobox enter kali

# Kali-Tools installieren
sudo apt update
sudo apt install kali-linux-default

# Security-Tools testen
nmap --version
metasploit --version
wireshark --version

# Exit
exit
```

### Auf CachyOS:

```bash
# Distrobox installieren
sudo pacman -S distrobox podman

# Gleiche Kali-Container nutzen? JA!
# Weil @containers auf BTRFS-Subvolume ist!

distrobox list
# Zeigt: kali (erstellt auf Pop!_OS)

distrobox enter kali
# Funktioniert auch auf CachyOS!
```

**Magic: Container sind SHARED!**
- Container-Storage auf `/var/lib/distrobox`
- Gemountet von BTRFS `@containers` Subvolume
- Pop!_OS erstellt Container → CachyOS sieht ihn!
- CachyOS erstellt Container → Pop!_OS sieht ihn!

### Weitere Distrobox-Container:

```bash
# Arch (für AUR)
distrobox create --name arch --image archlinux

# Fedora (bleeding edge)
distrobox create --name fedora --image fedora:latest

# Debian (stable)
distrobox create --name debian --image debian:stable

# Ubuntu (compatibility)
distrobox create --name ubuntu --image ubuntu:latest

# Alpine (minimal)
distrobox create --name alpine --image alpine:latest

# Alle Container in beiden Distros verfügbar!
```

---

## 📸 BTRFS SNAPSHOTS

### Automatische Snapshots mit Timeshift:

**Auf Pop!_OS:**

```bash
# Timeshift installieren
sudo apt install timeshift

# GUI starten
timeshift-gtk

# Konfiguration:
- Snapshot Type: BTRFS
- Location: /dev/nvme0n1p5 (@snapshots subvolume)
- Schedule:
  - Daily: 7 Snapshots behalten
  - Weekly: 4 Snapshots behalten
  - Monthly: 2 Snapshots behalten
- Include /home: JA!
```

**Auf CachyOS:**

```bash
# Timeshift installieren
sudo pacman -S timeshift

# Gleiche Konfiguration wie Pop!_OS
# Snapshots werden geteilt!
```

### Manuelle Snapshots:

```bash
# Vor wichtigen Änderungen:
sudo btrfs subvolume snapshot /home /snapshots/home-$(date +%Y%m%d-%H%M%S)

# Liste aller Snapshots:
sudo btrfs subvolume list /home

# Snapshot wiederherstellen (bei Problemen):
# Von Live-USB booten:
sudo mount /dev/nvme0n1p5 /mnt
sudo btrfs subvolume delete /mnt/@home
sudo btrfs subvolume snapshot /mnt/@snapshots/home-20251014-120000 /mnt/@home
sudo reboot
```

---

## 🔄 GRÖSSEN-ANPASSUNG (DAS HIGHLIGHT!)

### BTRFS Subvolumes anpassen:

**Problem bei klassischen Partitionen:**
```
/home ist voll! (200GB)
/home verkleinern? → Daten verschieben, neu partitionieren (RISIKO!)
```

**Mit BTRFS Subvolumes:**
```
/home ist voll? → Automatisch mehr Platz aus Pool!
Kein Eingriff nötig!
```

**BTRFS Pool-Größe:**
```
Pool: 283 GB
├── @home:       aktuell ~180 GB (wächst automatisch bis ~283GB)
├── @snapshots:  aktuell ~15 GB
└── @containers: aktuell ~8 GB

Wenn @home mehr braucht: Nimmt automatisch Platz von Pool!
Wenn @snapshots mehr braucht: Nimmt automatisch Platz von Pool!
```

**Manuelle Quota (optional):**
```bash
# @home auf max 250GB limitieren
sudo btrfs qgroup limit 250G /home

# Limit wieder entfernen
sudo btrfs qgroup limit none /home
```

### Root-Partitionen anpassen:

**Pop!_OS oder CachyOS zu klein?**

```bash
# Von Live-USB booten
sudo gparted

# Partition verkleinern/vergrößern:
1. Unmount die Partition
2. Resize (nach links/rechts verschieben)
3. Apply

# WICHTIG: Nur ext4-Partitionen (p3, p4)!
# BTRFS-Pool (p5) separat!
```

**Beispiel: Pop!_OS braucht mehr Platz**

```
Vorher:
├── p3 Pop!_OS:  100 GB (voll!)
├── p4 CachyOS:  100 GB (nur 40GB genutzt)
└── p5 BTRFS:    283 GB

Nachher:
├── p3 Pop!_OS:  150 GB (+50GB)
├── p4 CachyOS:   50 GB (-50GB)
└── p5 BTRFS:    283 GB (unverändert)
```

**Vorteil:** /home (BTRFS) ist unberührt!

---

## 🎯 KALI LINUX FÜR SECURITY

### Option A: Distrobox (EMPFOHLEN!)

```bash
# Kali-Container erstellen
distrobox create --name kali --image kalilinux/kali-rolling

# Kali betreten
distrobox enter kali

# Kali-Metapackages installieren
sudo apt update
sudo apt install kali-linux-default  # Basis-Tools
# ODER:
sudo apt install kali-linux-everything  # Alle Tools (20GB+!)

# Security-Tools nutzen:
nmap -sV target.com
msfconsole  # Metasploit
wireshark   # Network Analysis
burpsuite   # Web Security
nikto       # Web Scanner
sqlmap      # SQL Injection
```

**Vorteile:**
- ✅ Kali in 5 Minuten ready
- ✅ Kein Reboot nötig
- ✅ Zugriff auf deine Tools in /home
- ✅ Von Pop!_OS & CachyOS nutzbar
- ✅ GUI-Tools funktionieren (Wireshark, Burp Suite)

### Option B: Kali auf USB-Stick (Persistent)

```bash
# Ventoy auf USB installieren
# Kali-ISO auf USB kopieren
# Beim Boot: F12 → USB → Kali wählen

# Persistent Storage erstellen:
# Ventoy unterstützt Kali-Persistence!
# → Änderungen bleiben erhalten
```

**Vorteile:**
- ✅ Native Performance
- ✅ Komplett isoliert vom System
- ✅ Bootfähig von jedem PC
- ✅ Forensik-Tools funktionieren besser

**Wann welche Option?**

```
Distrobox:
✅ Schnelle Security-Tests
✅ Web-Security (Burp, OWASP ZAP)
✅ Network-Scanning (nmap, nikto)
✅ Scripting & Automation

USB-Stick:
✅ Hardware-Tests
✅ WiFi-Hacking (benötigt USB-WiFi-Adapter)
✅ Forensik
✅ Bootkit-Analyse
```

### Security-Best-Practices:

```bash
# Kali NUR für Testing/Learning!
# NICHT für illegale Aktivitäten!

# Eigene Test-Umgebung:
# - VMs für Pentesting
# - HackTheBox
# - TryHackMe
# - DVWA (Damn Vulnerable Web App)

# Niemals:
# - Fremde Systeme ohne Erlaubnis scannen
# - Exploits auf Production-Systeme
# - Tools ohne Verständnis nutzen
```

---

## 🔐 SHARED /HOME SECURITY

### User-IDs synchronisieren:

**Problem:**
Pop!_OS erstellt User "stefan" mit UID 1000.
CachyOS erstellt User "stefan" mit UID 1001.
→ File-Permissions stimmen nicht!

**Lösung:**

**Auf Pop!_OS (erste Installation):**
```bash
# UID prüfen
id -u
# Output: 1000

# Notieren: stefan = UID 1000, GID 1000
```

**Auf CachyOS (zweite Installation):**
```bash
# User mit gleicher UID erstellen!
# Während Installation: User "stefan" erstellen
# System wählt automatisch UID 1000 (wenn noch frei)

# Nach Installation prüfen:
id -u
# Output: 1000 (sollte gleich sein!)

# Falls unterschiedlich (z.B. 1001):
sudo usermod -u 1000 stefan
sudo groupmod -g 1000 stefan
sudo chown -R stefan:stefan /home/stefan
```

### Permissions-Check:

```bash
# Auf beiden Systemen:
ls -la ~/Documents
# Sollte zeigen: stefan stefan (nicht stefan root!)

# Wenn Permissions kaputt:
sudo chown -R $(whoami):$(whoami) ~/
```

---

## 🎨 DESKTOP-ENVIRONMENTS

### Pop!_OS = GNOME

**Standard:** GNOME 44+ (Stock Pop!_OS)

**Config-Location:**
```
~/.config/gnome-*
~/.local/share/gnome-*
```

### CachyOS = Flexible

**Bei Installation wählen:**
- KDE Plasma (empfohlen für CachyOS)
- GNOME
- XFCE
- i3wm
- Hyprland

**WICHTIG: Config-Konflikte vermeiden!**

**Empfehlung:**
```
Pop!_OS:  GNOME  (Standard)
CachyOS:  KDE    (Unterscheidet sich)

Vorteil: Keine Config-Konflikte in /home!
```

**Config-Locations:**
```
GNOME:  ~/.config/gnome-*
KDE:    ~/.config/plasma-*
→ Keine Überschneidung!
```

---

## 📊 SPEICHERPLATZ-ÜBERSICHT

### Nach Installation:

```
/dev/nvme0n1p1  EFI               1 GB      (FAT32)
├── Used:                      ~200 MB
└── Free:                      ~800 MB

/dev/nvme0n1p2  Swap             16 GB      (swap)
├── Used:                    dynamisch
└── RAM-Overflow

/dev/nvme0n1p3  Pop!_OS         100 GB      (ext4)
├── System:                    ~15 GB
├── Apps:                      ~20 GB
└── Free:                      ~65 GB

/dev/nvme0n1p4  CachyOS         100 GB      (ext4)
├── System:                    ~12 GB
├── Apps:                      ~15 GB
└── Free:                      ~73 GB

/dev/nvme0n1p5  BTRFS Pool      283 GB      (BTRFS)
├── @home:                    ~100 GB (wächst dynamisch)
│   ├── Documents:              ~20 GB
│   ├── Projects:               ~30 GB
│   ├── .config:                 ~5 GB
│   └── RASSELBANDE:            ~45 GB
├── @snapshots:                 ~15 GB (Timeshift)
└── @containers:                 ~8 GB (Distrobox)
    ├── kali:                    ~4 GB
    ├── arch:                    ~2 GB
    └── fedora:                  ~2 GB
```

**Total Used:** ~285 GB / 500 GB
**Total Free:** ~215 GB

**Flexibel:**
- @home kann bis ~283GB wachsen (automatisch!)
- Pop!_OS/CachyOS Root-Partitionen fix (aber mit GParted anpassbar)

---

## 🚀 GRUB BOOT-MENÜ

### Nach Installation:

```
GRUB Boot Menu
├── Pop!_OS
├── CachyOS
├── Advanced Options for Pop!_OS
│   ├── Recovery Mode
│   └── Older Kernels
├── Advanced Options for CachyOS
│   ├── Recovery Mode
│   └── Older Kernels
└── UEFI Firmware Settings
```

### GRUB Anpassen:

```bash
# Timeout ändern (Standard: 5 Sekunden)
sudo nano /etc/default/grub

# Ändern:
GRUB_TIMEOUT=10  # 10 Sekunden Zeit zum Wählen

# Standard-Boot ändern:
GRUB_DEFAULT=0   # Pop!_OS (erste Zeile)
GRUB_DEFAULT=1   # CachyOS (zweite Zeile)

# GRUB neu generieren:
sudo update-grub
```

### GRUB Theme (optional):

```bash
# Schöneres GRUB-Menü
git clone https://github.com/vinceliuice/grub2-themes
cd grub2-themes
sudo ./install.sh -t vimix
```

---

## 🛠️ TROUBLESHOOTING

### Problem: Shared /home funktioniert nicht

**Symptom:** Dateien nicht sichtbar in CachyOS

**Lösung:**
```bash
# In CachyOS:
mount | grep home
# Wenn leer: fstab falsch!

# fstab prüfen:
cat /etc/fstab | grep home

# Sollte sein:
UUID=<UUID>  /home  btrfs  subvol=@home,defaults,compress=zstd  0  0

# UUID prüfen:
sudo blkid /dev/nvme0n1p5

# Manuell mounten:
sudo mount -o subvol=@home /dev/nvme0n1p5 /home
```

### Problem: BTRFS Subvolume voll

**Symptom:** "No space left on device" obwohl Pool Platz hat

**Lösung:**
```bash
# BTRFS Balance ausführen (Platz freigeben)
sudo btrfs balance start /home

# Quota prüfen (falls aktiviert)
sudo btrfs qgroup show /home

# Alte Snapshots löschen
sudo btrfs subvolume list /snapshots
sudo btrfs subvolume delete /snapshots/home-old-snapshot
```

### Problem: GRUB findet Pop!_OS/CachyOS nicht

**Symptom:** Nur eine Distro im Boot-Menü

**Lösung:**
```bash
# In der installierten Distro (z.B. CachyOS):
sudo update-grub
# GRUB scannt automatisch nach anderen Distros

# Falls weiterhin Problem:
sudo os-prober
sudo update-grub

# Manuell GRUB neu installieren:
sudo grub-install /dev/nvme0n1
sudo update-grub
```

### Problem: Permission Denied in /home

**Symptom:** "Permission denied" beim Zugriff auf Dateien

**Lösung:**
```bash
# UID/GID prüfen:
id -u  # Pop!_OS
id -u  # CachyOS (sollte gleich sein!)

# Wenn unterschiedlich:
# In der Distro mit falscher UID:
sudo usermod -u 1000 stefan
sudo groupmod -g 1000 stefan
sudo chown -R stefan:stefan /home/stefan
```

### Problem: Distrobox-Container nicht shared

**Symptom:** Container in CachyOS nicht sichtbar

**Lösung:**
```bash
# Prüfen ob /var/lib/distrobox auf BTRFS gemounted ist:
mount | grep distrobox

# Wenn nicht:
sudo mkdir -p /var/lib/distrobox
sudo mount -o subvol=@containers /dev/nvme0n1p5 /var/lib/distrobox

# In fstab eintragen (permanent):
echo "UUID=<UUID>  /var/lib/distrobox  btrfs  subvol=@containers,defaults  0  0" | sudo tee -a /etc/fstab
```

---

## 📋 INSTALLATIONS-CHECKLISTE

### Vorbereitung:
- [ ] Backup von Windows (LAST-WINDOWS-GOODBYE.ps1)
- [ ] Pop!_OS ISO heruntergeladen
- [ ] CachyOS ISO heruntergeladen
- [ ] Bootfähige USB-Sticks erstellt
- [ ] Dieses Dokument ausgedruckt/gespeichert

### Phase 1: Partitionierung
- [ ] Von Pop!_OS Live-USB booten
- [ ] GParted öffnen
- [ ] 5 Partitionen erstellen (EFI, Swap, PopOS, CachyOS, BTRFS)
- [ ] BTRFS Subvolumes erstellen (@home, @snapshots, @containers)

### Phase 2: Pop!_OS
- [ ] Pop!_OS installieren (Custom Partitioning)
- [ ] Pop!_OS /home auf BTRFS @home umbiegen
- [ ] fstab anpassen (UUID von nvme0n1p5)
- [ ] Reboot & Testen
- [ ] /snapshots mounten
- [ ] Distrobox installieren

### Phase 3: CachyOS
- [ ] Von CachyOS USB booten
- [ ] Manual Partitioning
- [ ] /home als BTRFS @home mounten (NICHT formatieren!)
- [ ] Installation durchführen
- [ ] GRUB prüft beide Systeme
- [ ] Reboot in CachyOS
- [ ] Shared /home verifizieren (Dateien von Pop!_OS sichtbar?)
- [ ] Distrobox installieren

### Phase 4: Post-Installation
- [ ] Timeshift in beiden Systemen konfigurieren
- [ ] Kali-Container erstellen (Distrobox)
- [ ] Weitere Container nach Bedarf
- [ ] RASSELBANDE-Integration (CODE's Anleitung)
- [ ] Windows-VM erstellen (optional)
- [ ] FIRST-LINUX-HELLO.sh ausführen

### Phase 5: Validierung
- [ ] Beide Systeme booten & testen
- [ ] /home Dateien in beiden sichtbar?
- [ ] User-IDs gleich? (id -u in beiden)
- [ ] Distrobox-Container in beiden sichtbar?
- [ ] Snapshots funktionieren?
- [ ] BTRFS Platz-Sharing funktioniert?

---

## 🎓 WICHTIGE BEFEHLE

### BTRFS:
```bash
# Subvolumes listen
sudo btrfs subvolume list /home

# Platz-Nutzung
sudo btrfs filesystem usage /home

# Balance (Platz optimieren)
sudo btrfs balance start /home

# Snapshot erstellen
sudo btrfs subvolume snapshot /home /snapshots/home-backup

# Snapshot löschen
sudo btrfs subvolume delete /snapshots/old-snapshot
```

### Distrobox:
```bash
# Container listen
distrobox list

# Container erstellen
distrobox create --name kali --image kalilinux/kali-rolling

# Container betreten
distrobox enter kali

# Container löschen
distrobox rm kali

# Container stoppen
distrobox stop kali

# App exportieren
distrobox-export --app firefox
```

### GRUB:
```bash
# GRUB neu scannen
sudo update-grub

# GRUB neu installieren
sudo grub-install /dev/nvme0n1

# GRUB-Config editieren
sudo nano /etc/default/grub
```

---

## 🌟 ZUSAMMENFASSUNG

**Dein Setup ist OPTIMAL!** 🎯

**Vorteile:**
1. ✅ **Zwei native Distros** - Pop!_OS & CachyOS mit voller Performance
2. ✅ **Shared /home** - Daten überall gleich, keine Duplikation
3. ✅ **BTRFS Flexibilität** - /home wächst/schrumpft automatisch
4. ✅ **Snapshots** - Backups in Sekunden, einfaches Rollback
5. ✅ **Distrobox** - Kali & andere Distros ohne Partitionierung
6. ✅ **Container-Sharing** - Container in beiden Distros verfügbar
7. ✅ **Einfache Größenanpassung** - BTRFS-Pool dynamisch
8. ✅ **RASSELBANDE-kompatibel** - /opt/shared funktioniert überall
9. ✅ **Zukunftssicher** - Später erweiterbar

**Das beste aus allen Welten!** 🌟

---

**Erstellt von:** MICK 🤖
**Für:** Stefan's perfektes Multi-Boot-Setup
**Datum:** 2025-10-14
**Version:** 1.0 - Custom Hybrid

Bei Fragen während Installation: SYNAPSE-Nachricht! 📬

**Viel Erfolg beim Setup!** 🚀
