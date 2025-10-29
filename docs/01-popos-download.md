# 📥 Pop!_OS Download-Anleitung für stlas

**Datum:** 2025-10-04
**System:** Lenovo Legion 5 (RTX 2060, i7-10750H, 16GB RAM)
**Ziel:** Pop!_OS Installation mit NVIDIA-Support

---

## 🎯 Welche Version brauchst du?

**Pop!_OS 22.04 LTS - NVIDIA Version** ✅

### Warum NVIDIA-Version?
- ✅ RTX 2060 ist verbaut
- ✅ Proprietary NVIDIA-Treiber vorinstalliert
- ✅ Keine manuelle Treiberinstallation nötig
- ✅ Optimiert für Gaming & GPU-Computing

---

## 📥 Download-Schritte

### 1. Offizielle Website
```
https://pop.system76.com/
```

### 2. Version auswählen
- **Pop!_OS 22.04 LTS**
- **NVIDIA (ISO)**
- Größe: ~2.5 GB

### 3. Download-Link (aktuell)
```
https://iso.pop-os.org/22.04/amd64/nvidia/
```
Direkter Link zur ISO:
```
pop-os_22.04_amd64_nvidia_<build>.iso
```

### 4. SHA256-Checksumme prüfen (WICHTIG!)
**Windows PowerShell:**
```powershell
Get-FileHash .\pop-os_22.04_amd64_nvidia_*.iso -Algorithm SHA256
```

Vergleiche mit offizieller Checksumme von:
```
https://pop.system76.com/docs/
```

---

## 📊 System-Anforderungen (erfüllt!)

| Anforderung | Dein System | Status |
|-------------|-------------|--------|
| 64-bit CPU | i7-10750H | ✅ |
| 4GB RAM | 16GB RAM | ✅✅ |
| 20GB Festplatte | C: 456GB (95% voll) | ✅ |
| UEFI Boot | Legion 5 (2020+) | ✅ |
| GPU | RTX 2060 | ✅ NVIDIA-Version! |

---

## ⚠️ Wichtige Hinweise

### NVIDIA vs Intel/AMD Version
- **NVIDIA** → RTX 2060 (dein System!)
- **Intel/AMD** → Nur für integrierte/AMD GPUs

### LTS vs. Nicht-LTS
- **22.04 LTS** → Support bis 2027 (empfohlen!)
- Neuere Versionen → Kürzerer Support

### Dual-Boot oder Clean-Install?
**Clean-Install empfohlen wegen:**
- C: ist 95% voll
- Frischer Start ohne Windows-Ballast
- A: Drive bleibt erhalten (separate Partition)

---

## 📍 Download-Speicherort

Empfehlung:
```
C:\Users\Laszc\Downloads\pop-os_22.04_amd64_nvidia.iso
```

Oder auf A: (falls C: zu voll):
```
A:\Migration\pop-os_22.04_amd64_nvidia.iso
```

---

## ✅ Nächste Schritte

Nach erfolgreichem Download:
1. SHA256-Checksumme verifizieren
2. Bootfähigen USB-Stick erstellen (siehe nächste Anleitung)
3. BIOS-Einstellungen vorbereiten

---

**MICK-Tipp:** 💡
Pop!_OS ist speziell für System76-Hardware entwickelt, läuft aber perfekt auf Gaming-Laptops wie dem Legion 5. NVIDIA-Treiber sind out-of-the-box dabei - kein manuelles Gefummel!
