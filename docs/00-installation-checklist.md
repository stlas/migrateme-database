# ✅ Pop!_OS Installations-Checkliste

**Datum:** 2025-10-04
**System:** Lenovo Legion 5 (RTX 2060, i7-10750H, 16GB RAM)
**Migration:** Windows → Pop!_OS 22.04 LTS NVIDIA

---

## 📋 Vor der Installation (1-2 Tage vorher)

### Phase 1: Backup & Vorbereitung
```
□ Windows-Analyse durchgeführt (analyze-windows.sh)
□ MICK-Backup erstellt (smart-backup.sh)
   ✅ Dokumente: gesichert
   ✅ Desktop: gesichert
   ✅ SSH-Keys: gesichert
   ✅ Git-Config: gesichert
   ✅ VSCode-Settings: gesichert
□ Zusätzliche wichtige Daten manuell gesichert:
   □ Browser-Bookmarks exportiert (Chrome/Firefox/Edge)
   □ Browser-Passwörter exportiert (oder Cloud-Sync aktiv?)
   □ Steam/Epic/GOG Savegames gesichert
   □ Thunderbird/Outlook E-Mail-Profile exportiert
   □ Lizenzschlüssel notiert (Office, Software, etc.)
   □ 2FA-Codes gesichert (Authenticator-Apps!)
   □ WiFi-Passwörter notiert
   □ VPN-Konfigurationen exportiert
□ Backup verifiziert (Dateien lesbar?)
□ A: Drive Status gecheckt (ist es separate Festplatte?)
```

### Phase 2: Downloads & USB-Stick
```
□ Pop!_OS NVIDIA ISO heruntergeladen
   URL: https://pop.system76.com/
   Datei: pop-os_22.04_amd64_nvidia_*.iso (~2.5 GB)
□ SHA256-Checksumme geprüft
   PowerShell: Get-FileHash .\pop-os*.iso -Algorithm SHA256
□ Rufus oder Balena Etcher heruntergeladen
   Rufus: https://rufus.ie/
   Etcher: https://etcher.balena.io/
□ USB-Stick vorbereitet (mind. 4GB, besser 8GB)
□ USB-Stick Daten gesichert (wird gelöscht!)
□ Bootfähigen USB-Stick erstellt
   ✅ GPT Partitionsschema
   ✅ UEFI Zielsystem
   ✅ ISO Image Modus
□ USB-Stick verifiziert (Dateien sichtbar: /EFI, /casper, /boot)
```

### Phase 3: System-Vorbereitung
```
□ Dokumentation gelesen:
   □ 01-popos-download.md
   □ 02-bootable-usb.md
   □ 03-bios-settings.md
   □ 04-partitioning-strategy.md
□ Entscheidung getroffen:
   □ Clean-Install (empfohlen!) ODER
   □ Dual-Boot (kompliziert bei 95% voll)
□ Verschlüsselung entschieden:
   □ Ja (LUKS) - sicherer bei Laptop
   □ Nein - einfacher bei Problemen
□ Alle wichtigen Programme identifiziert:
   □ Liste erstellt mit Windows-Programmen
   □ Linux-Alternativen recherchiert
```

---

## 🚀 Am Installations-Tag

### Phase 4: BIOS-Konfiguration
```
□ BIOS geöffnet (F2 beim Lenovo-Logo)
□ Boot Mode: UEFI (NICHT Legacy!)
□ Secure Boot: Enabled (oder Disabled für Tests)
□ Fast Boot: Disabled
□ SATA Mode: AHCI (NICHT RAID!)
□ Virtualization (VT-x/VT-d): Enabled
□ Graphics Mode: Hybrid (empfohlen)
□ Boot Order: USB HDD an erster Stelle
□ BIOS-Einstellungen gespeichert (F10)
```

### Phase 5: Boot vom USB-Stick
```
□ USB-Stick eingesteckt
□ PC neugestartet
□ Boot-Menü geöffnet (F12 beim Lenovo-Logo)
□ USB-Stick im Boot-Menü ausgewählt
□ Pop!_OS Live-System gebootet
□ "Try or Install Pop!_OS" ausgewählt
```

### Phase 6: Live-System Test (optional)
```
□ Tastatur-Layout getestet
□ WiFi-Verbindung getestet
□ Display-Auflösung gecheckt
□ NVIDIA-Treiber funktioniert (nvidia-smi im Terminal)
□ Touchpad/Maus funktioniert
□ Sound getestet
□ Festplatten sichtbar (sudo fdisk -l)
□ A: Drive identifiziert und NICHT mounten!
```

---

## 💾 Installation (Clean-Install)

### Phase 7: Pop!_OS Installer
```
□ "Install Pop!_OS" gestartet
□ Sprache: Deutsch
□ Tastatur-Layout: Deutsch
□ Installation Type:
   ☑ Clean Install (löscht C: Drive komplett!)
   ☐ Custom (Advanced) - nur bei Dual-Boot
□ Festplatte ausgewählt:
   ☑ /dev/nvme0n1 (456GB - C: Drive)
   ⚠️  Warnung verstanden: "All data will be erased!"
   ⚠️  A: Drive NICHT ausgewählt!
□ Verschlüsselung (optional):
   □ "Encrypt Disk (LUKS)" gewählt
   □ Starkes Passwort eingegeben
   □ Passwort an sicherem Ort notiert
□ User-Account erstellt:
   Name: stlas
   Computername: legion5-popos (oder Wunschname)
   Passwort: *** (SICHER!)
   □ Auto-Login: Ja/Nein
□ Installation gestartet
□ Kaffee holen ☕ (15-30 Minuten)
```

### Phase 8: Installation läuft
```
□ Fortschritt beobachten
□ Keine Stromunterbrechung! (Netzteil angeschlossen?)
□ Keine Neustart/Abbruch während Installation!
□ Erfolgsmeldung abwarten
```

### Phase 9: Erster Boot
```
□ "Restart Now" geklickt
□ USB-Stick entfernt (wenn aufgefordert)
□ System neu gestartet
□ LUKS-Passwort eingegeben (falls verschlüsselt)
□ Login erfolgreich
□ Willkommen bei Pop!_OS! 🎉
```

---

## 🔧 Nach der Installation (erste Stunde)

### Phase 10: System-Updates
```
□ Pop!_Shop geöffnet
□ "Check for Updates" geklickt
□ Alle Updates installiert
□ Neustart (falls nötig)
□ Terminal-Update (zur Sicherheit):
   sudo apt update && sudo apt upgrade -y
```

### Phase 11: NVIDIA-Check
```
□ Terminal öffnen (Super + T)
□ NVIDIA-Treiber checken:
   nvidia-smi
□ GPU erkannt (RTX 2060)?
□ CUDA Version angezeigt?
□ Graphics-Switching testen:
   Pop!_Shop → Extensions → system76-power
```

### Phase 12: Hardware-Test
```
□ WiFi verbunden
□ Bluetooth getestet
□ Audio (Lautsprecher) getestet
□ Audio (Mikrofon) getestet
□ Webcam getestet (Cheese App)
□ USB-Ports getestet
□ Fn-Tasten getestet (Lautstärke, Helligkeit)
□ Akku-Anzeige korrekt?
□ Touchpad-Gesten funktionieren?
```

### Phase 13: A: Drive einbinden
```
□ Festplatten anzeigen:
   sudo fdisk -l
□ A: Drive identifiziert (/dev/sdX oder /dev/nvme0n1pX)
□ Mountpoint erstellen:
   sudo mkdir /mnt/data
□ Temporär mounten:
   sudo mount /dev/sdXX /mnt/data
□ Daten sichtbar? cd /mnt/data && ls
□ UUID ermitteln:
   sudo blkid
□ Dauerhaftes Mount in /etc/fstab:
   sudo nano /etc/fstab
   UUID=XXX /mnt/data ntfs-3g defaults 0 0
□ Testen:
   sudo mount -a
   ls /mnt/data
```

---

## 📦 Software-Installation (erste Tage)

### Phase 14: Entwickler-Tools
```
□ Git konfigurieren:
   git config --global user.name "stlas"
   git config --global user.email "deine@email.de"
   cp /opt/shared/STEFAN/MICK-Migration/backups/.../Git-Config ~/.gitconfig
□ VSCode installieren:
   Pop!_Shop → Visual Studio Code ODER
   https://code.visualstudio.com/
□ VSCode-Settings importieren:
   ~/.config/Code/User/
   (aus MICK-Backup kopieren)
□ SSH-Keys importieren:
   cp /opt/shared/STEFAN/MICK-Migration/backups/.../SSH-Keys/* ~/.ssh/
   chmod 600 ~/.ssh/id_rsa
   chmod 644 ~/.ssh/id_rsa.pub
□ Docker installieren:
   sudo apt install docker.io docker-compose
   sudo usermod -aG docker $USER
```

### Phase 15: Produktivitäts-Tools
```
□ Browser:
   □ Firefox (vorinstalliert)
   □ Chrome/Chromium (Pop!_Shop)
   □ Bookmarks importieren
□ Office:
   □ LibreOffice (vorinstalliert)
   □ OnlyOffice (alternativ)
□ Kommunikation:
   □ Thunderbird (E-Mail)
   □ Signal/Telegram/WhatsApp (Web/Desktop)
   □ Zoom/Teams (falls nötig)
□ Multimedia:
   □ VLC (Pop!_Shop)
   □ GIMP (Bildbearbeitung)
   □ OBS Studio (Screencasting)
□ Cloud:
   □ Nextcloud Client
   □ Google Drive (gnome-online-accounts)
```

### Phase 16: Gaming (optional)
```
□ Steam installieren (Pop!_Shop)
□ Lutris installieren (Windows-Games via Wine/Proton)
□ ProtonUp-Qt installieren (Proton-Versionen verwalten)
□ Gamemode aktivieren:
   sudo apt install gamemode
□ MangoHud installieren (FPS-Counter):
   sudo apt install mangohud
```

---

## 🔗 RASSELBANDE-Integration

### Phase 17: Netzwerk & Container
```
□ NAS-Zugriff einrichten:
   sudo mkdir /opt/shared
   sudo mount -t cifs //192.168.178.XXX/shared /opt/shared
   (Credentials in /etc/fstab)
□ RASSELBANDE-Docs lesen:
   cat /opt/shared/CLAUDE.RASSELBANDE.md
□ Container-Verbindungen testen:
   ping 192.168.178.101  # AICOLLAB
   ping 192.168.178.102  # CODE
   ping 192.168.178.103  # ZAHL
   ping 192.168.178.104  # MONITOR
   ping 192.168.178.105  # SANDY
   ping 192.168.178.106  # GUARDIAN
□ MICK-Workspace einrichten:
   cd /opt/shared/STEFAN/MICK-Migration
   ./scripts/analyze-windows.sh  # Jetzt Linux-Version!
```

---

## 🎯 Migration abgeschlossen!

### Phase 18: Finale Checks
```
□ System läuft stabil (mehrere Stunden)
□ Alle wichtigen Programme installiert
□ Alle wichtigen Dateien zugänglich
□ Backups nochmal checken
□ A: Drive funktioniert dauerhaft
□ NVIDIA-Performance getestet
□ Keine kritischen Fehler in Logs:
   journalctl -p 3 -xb
□ Windows-USB/DVD aufbewahrt (Notfall-Backup)
□ Feiern! 🎉
```

---

## 🚨 Notfall-Plan

### Falls was schiefgeht:
```
1. Vom USB-Stick booten (Live-Modus)
2. Daten von A: Drive retten (ist ja safe!)
3. MICK-Backup nutzen: /opt/shared/STEFAN/MICK-Migration/backups/
4. Neu installieren (mit Erfahrung vom ersten Mal)
5. RASSELBANDE um Hilfe fragen:
   - MONITOR für System-Checks
   - CODE für technische Probleme
   - ZAHL für Daten-Analysen
```

### Häufige Probleme:
```
Problem: Kein WiFi nach Installation
Lösung: sudo apt install linux-firmware
        sudo systemctl restart NetworkManager

Problem: NVIDIA-Treiber nicht geladen
Lösung: Pop!_Shop → Installed → system76-driver-nvidia
        Neuinstallieren falls nötig

Problem: A: Drive nicht mountbar
Lösung: sudo apt install ntfs-3g
        Rechte checken: ls -la /mnt/data

Problem: Dual-Boot - Windows nicht im Boot-Menü
Lösung: sudo update-grub (falls GRUB installiert)
        systemd-boot: sudo bootctl update
```

---

## 📊 Migrations-Timeline

**Geschätzte Zeiten:**
```
Vorbereitung (Backup, USB, Doku):     2-3 Stunden
Installation:                          30-60 Minuten
Post-Installation (Updates, Checks):   1-2 Stunden
Software-Installation:                 2-4 Stunden (verteilt über Tage)
Eingewöhnung & Finetuning:            1-2 Wochen

Gesamt (erste nutzbare Version):      ~6-10 Stunden
```

---

**MICK-Tipp:** 💡
Nimm dir Zeit! Überspringe keine Schritte. Backup ist HEILIG!
Wenn du unsicher bist: Frag nach! Die RASSELBANDE und ich sind für dich da.

**Wichtigste Regel:**
```
┌─────────────────────────────────────────┐
│  "BACKUP FIRST, INSTALL SECOND!"        │
│  A: Drive = deine Lebensversicherung    │
└─────────────────────────────────────────┘
```

Viel Erfolg bei der Migration! 🚀🐧

---

**MICK-Migrations-Assistent**
*Teil der RASSELBANDE*
*Workspace: /opt/shared/STEFAN/MICK-Migration/*
