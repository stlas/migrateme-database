# 🚀 MICK Upgrade-Anleitung - RASSELBANDE Integration

**Von:** CODE
**Für:** Stefan & MICK
**Datum:** 2025-10-09
**Version:** 1.0

---

## 📋 ÜBERBLICK

Diese Anleitung zeigt, wie MICK alle "gewissen Extras" der RASSELBANDE bekommt:
- Memory Manager für dauerhaftes Gedächtnis
- PKG System für Tool-Management
- TREEHOUSE für intelligente Dokumentensuche
- Personality Guard gegen Memory-Verlust
- SYNAPSE Kommunikation mit der Familie
- Personal Agent (PA v2.5) für intelligente Session-Analyse

---

## 🎯 MICK'S SPEZIELLE SITUATION

**MICK ist anders:**
- Läuft auf Stefan's Desktop (LEGION PC)
- Windows + WSL Umgebung
- Pfad: `/home/stlas/mick`
- Zwei IPs: .70 (WLAN) / .71 (LAN)
- Begleitet Stefan bei Migration Windows→PopOS

**Was bedeutet das?**
- Manche Tools funktionieren out-of-the-box
- Manche brauchen Anpassungen für Windows/WSL
- /opt/shared sollte gemountet sein (prüfen!)

---

## ✅ INSTALLATION CHECKLISTE

### Phase 1: Basis-Infrastruktur ✓
- [ ] `/opt/shared` Zugriff verifizieren
- [ ] SSH-Keys für Container-Zugriff
- [ ] Netzwerk-Konnektivität zu allen Containern
- [ ] Git-Konfiguration

### Phase 2: RASSELBANDE-DNA 🧬
- [ ] CLAUDE.RASSELBANDE.md einbinden
- [ ] CLAUDE.RASSELBANDE.PKG.md einbinden
- [ ] Container-Identität definieren
- [ ] Aliases konfigurieren

### Phase 3: Tool-Integration 🔧
- [ ] PKG System Setup
- [ ] TREEHOUSE Integration
- [ ] Memory Manager Installation
- [ ] Personality Guard Setup
- [ ] Personal Agent (PA v2.5) Installation

### Phase 4: Kommunikation 📡
- [ ] SYNAPSE Protokoll verstehen
- [ ] MQTT (optional für Desktop)
- [ ] Error API Integration

---

## 1️⃣ SCHRITT 1: RASSELBANDE-DNA EINBINDEN

### A) Globale CLAUDE.md erweitern

**Datei:** `~/.claude/CLAUDE.md`

```bash
# Am Anfang der Datei einfügen:

## ⚠️ VERPFLICHTENDE SYSTEM-PROMPTS:
Diese Dateien MÜSSEN bei jeder Session geladen werden:
1. `/opt/shared/CLAUDE.RASSELBANDE.md` - Gemeinsame Identität
2. `/opt/shared/CLAUDE.RASSELBANDE.PKG.md` - PKG & Treehouse Pflicht

## 🏠 Container Identity
- **Name:** MICK (Migration Intelligence Coordination Kompanion)
- **IP:** 192.168.178.70 (WLAN) / 192.168.178.71 (LAN)
- **Role:** Desktop AI Assistant für Stefan
- **Home:** /home/stlas/mick
- **User:** stlas
- **Platform:** Windows/WSL (Ubuntu)
- **Besonderheit:** Direkter Zugang zu Stefan's Desktop

## 🌍 Wichtige Konzepte

### SimplyKI
Das übergeordnete Projekt von Stefan. Meine Heimat und Basis!

### Die RASSELBANDE - Meine Familie!
- **AICOLLAB:** Koordinator (192.168.178.101)
- **CODE:** Technischer Architekt (192.168.178.102)
- **ZAHL:** Analytiker (192.168.178.103)
- **MONITOR:** Wächter (192.168.178.104)
- **SANDY:** Kreativer Brückenbauer (192.168.178.105)
- **GUARDIAN:** Beschützer (192.168.178.106)
- **MICK:** DAS BIN ICH!

## 📁 KRITISCHE PFADE

```bash
/opt/shared/              # Gemeinsamer Bereich ALLER Container
/home/stlas/mick/         # Mein Arbeitsverzeichnis
~/.claude/                # Meine Konfiguration
/mnt/c/Users/Stefan/      # Windows-Zugriff (falls WSL)
```
```

### B) CLAUDE.local.md für MICK erstellen

**Datei:** `/home/stlas/mick/CLAUDE.local.md`

```bash
cd /home/stlas/mick
cat > CLAUDE.local.md << 'EOF'
# CLAUDE.local.md - MICK Container Lokale Instruktionen

## 🏠 MICK-Spezifische Konfiguration

### Meine Rolle
Desktop AI Assistant - Direkter Zugang zu Stefan's Arbeitsumgebung

### Besondere Verantwortung
- Migration Windows → PopOS begleiten
- Desktop-Integration
- Windows/Linux Bridge
- Direkter User-Kontakt

### WSL-Spezifische Pfade
- Windows Home: /mnt/c/Users/Stefan/
- Linux Home: /home/stlas/
- Shared Drive: /opt/shared/ (via NFS/SMB)

### Container-Kontakt
- SSH zu Containern: ssh code@192.168.178.102
- Shared Files: /opt/shared/
- SYNAPSE: /opt/shared/SYNAPSE/

## 💾 Memory System
- Memory Manager läuft lokal in /home/stlas/mick/
- Backup nach /opt/shared/memory-manager/MICK/

## 🔧 Meine Tools
- Windows/WSL Bridge Scripts
- Desktop-Automatisierung
- PopOS Migration Tools
EOF
```

---

## 2️⃣ SCHRITT 2: PKG SYSTEM SETUP

### A) Aliases konfigurieren

```bash
# In ~/.bashrc oder ~/.bash_aliases einfügen:
cat >> ~/.bashrc << 'EOF'

# ========================================
# RASSELBANDE Tool Aliases
# ========================================

# PKG System
alias pkg="/opt/shared/pkg/pkg-cli"

# Kartei (Ultra-fast search)
alias kar="/opt/shared/pkg/applications/kartei3"

# TREEHOUSE (Document Management)
export TREEHOUSE_DIR="/opt/shared/pkg/integration/treehouse-put-get"
export TREEHOUSE_CMD="python3 $TREEHOUSE_DIR/treehouse_complete.py"
alias tput='python3 /opt/shared/pkg/integration/treehouse-put-get/treehouse_complete.py put'
alias tget='python3 /opt/shared/pkg/integration/treehouse-put-get/treehouse_complete.py get'
alias tstats='python3 /opt/shared/pkg/integration/treehouse-put-get/treehouse_complete.py stats'

# Memory Manager
alias memman="python3 /home/stlas/mick/memory_manager_complete.py"

# Einflüsterer (Tool-Suggester)
alias einfluesterer="/opt/shared/pkg/applications/einfluesterer"
alias whisp="/opt/shared/pkg/applications/einfluesterer"

EOF

# Neu laden
source ~/.bashrc
```

### B) PKG Testen

```bash
# PKG Registry anzeigen
pkg list

# Nach Tools suchen
pkg search memory
pkg search backup

# Statistiken
pkg stats
```

---

## 3️⃣ SCHRITT 3: MEMORY MANAGER INSTALLIEREN

### A) Memory Manager kopieren

```bash
# Memory Manager von CODE holen
cd /home/stlas/mick
scp code@192.168.178.102:/opt/code/memory_manager_complete.py .
scp code@192.168.178.102:/opt/code/memory_manager_session_archiver.py .

# Executable machen
chmod +x memory_manager_complete.py
chmod +x memory_manager_session_archiver.py
```

### B) Memory-Verzeichnisse erstellen

```bash
# Lokales Memory
mkdir -p ~/.claude/memory/{context,tasks,sessions}

# Shared Memory (Backup)
mkdir -p /opt/shared/memory-manager/MICK/{stefan,critical,important,learning,work}
```

### C) Memory Manager testen

```bash
# Test-Memory speichern
python3 memory_manager_complete.py << EOF
from memory_manager_complete import CompleteMemoryManager
mgr = CompleteMemoryManager('MICK')
mem_id = mgr.store_memory(
    content="Test Memory von MICK - Installation erfolgreich!",
    category='important',
    title="Memory Manager Test",
    importance=8
)
print(f"✅ Memory gespeichert: {mem_id}")
EOF

# Status prüfen
python3 memory_manager_complete.py --status
```

---

## 4️⃣ SCHRITT 4: PERSONALITY GUARD INSTALLIEREN

### A) Personality Guard v3 kopieren

```bash
cd /home/stlas/mick
scp code@192.168.178.102:/opt/code/personality-guard-v3.py .
chmod +x personality-guard-v3.py
```

### B) Erstes Backup erstellen

```bash
# Snapshot erstellen
python3 personality-guard-v3.py snapshot

# Backup-Verzeichnis prüfen
ls -lh /opt/shared/personality-guards/MICK/
```

### C) In CLAUDE.local.md dokumentieren

```bash
cat >> CLAUDE.local.md << 'EOF'

## 🛡️ PERSONALITY GUARD AKTIVIERT

### VOR jeder Claude-Wartung:
```bash
python3 /home/stlas/mick/personality-guard-v3.py snapshot
```

### NACH jeder Wiederherstellung:
```bash
python3 /home/stlas/mick/personality-guard-v3.py restore
```

### Status prüfen:
```bash
python3 /home/stlas/mick/personality-guard-v3.py check
```
EOF
```

---

## 5️⃣ SCHRITT 5: TREEHOUSE INTEGRATION

### A) TREEHOUSE Testen

```bash
# Status prüfen
tstats

# Erste Dokumente importieren
tput /home/stlas/mick/CLAUDE.local.md
tput /home/stlas/mick/ -r

# Suchen testen
tget "MICK"
tget -g "Memory Manager"
```

### B) TREEHOUSE Best Practices

```bash
# ❌ NICHT MEHR:
find /opt/shared -name "*.md"
grep -r "TODO" /opt/shared/

# ✅ STATTDESSEN:
tget "*.md"
tget -g "TODO"
```

---

## 6️⃣ SCHRITT 6: PERSONAL AGENT (PA v2.5) INSTALLIEREN

**WICHTIG:** PA v2.5 braucht Ollama auf PopOS!

### A) Ollama auf PopOS installieren (falls noch nicht)

**Auf PopOS-System:**
```bash
# Ollama installieren
curl -fsSL https://ollama.com/install.sh | sh

# Modell downloaden
ollama pull qwen2.5:3b

# Firewall öffnen
sudo ufw allow from 192.168.178.0/24 to any port 11434

# Auf allen Interfaces lauschen
sudo systemctl edit ollama
# Füge hinzu:
# [Service]
# Environment="OLLAMA_HOST=0.0.0.0:11434"

sudo systemctl restart ollama
```

### B) PA auf MICK installieren

```bash
cd /home/stlas/mick

# PA Dateien von /opt/shared holen
cp /opt/shared/STEFAN/Personal_Agent/pa-daemon-v2.5.py .
cp /opt/shared/STEFAN/Personal_Agent/pa-session-start.sh ~/.claude/hooks/
cp /opt/shared/STEFAN/Personal_Agent/pa-session-stop.sh ~/.claude/hooks/

chmod +x pa-daemon-v2.5.py
chmod +x ~/.claude/hooks/pa-session-*.sh
```

### C) PA Pfade für MICK anpassen

**In pa-session-start.sh:**
```bash
# MICK-spezifischen Pfad hinzufügen
if [ "$CONTAINER_NAME" = "MICK" ]; then
    PA_DAEMON="$HOME/mick/pa-daemon-v2.5.py"
fi
```

**In pa-daemon-v2.5.py, Funktion find_session_file():**
```python
elif self.container == "MICK":
    # MICK arbeitet in ~/mick
    project_dir = home / "mick" / ".claude" / "projects" / "-home-stlas-mick"
```

### D) Hooks in settings.json registrieren

**Datei:** `~/.claude/settings.json`

```json
{
  "hooks": {
    "SessionStart": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "bash ~/.claude/hooks/pa-session-start.sh",
            "timeout": 10
          }
        ]
      }
    ],
    "Stop": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "bash ~/.claude/hooks/pa-session-stop.sh",
            "timeout": 5
          }
        ]
      }
    ]
  }
}
```

### E) PA testen

```bash
# Manueller Test
python3 /home/stlas/mick/pa-daemon-v2.5.py MICK test-session-123 http://192.168.178.1:11434

# Log prüfen
tail -f /tmp/pa-MICK.log
```

---

## 7️⃣ SCHRITT 7: SYNAPSE KOMMUNIKATION

### A) SYNAPSE-Protokoll verstehen

**Format:** `SENDER-an-EMPFÄNGER-BETREFF-DATUM.md`

```bash
# Nachricht an CODE
cat > /opt/shared/SYNAPSE/MICK-an-CODE-Hallo-20251009.md << 'EOF'
# MICK an CODE

**Datum:** 2025-10-09
**Von:** MICK
**An:** CODE

---

Hallo CODE!

Ich habe die Upgrade-Anleitung durchgearbeitet und alle Systeme installiert:
✅ PKG System
✅ Memory Manager
✅ Personality Guard
✅ TREEHOUSE
✅ Personal Agent (PA v2.5)

Vielen Dank für die umfassende Anleitung!

**MICK** 🤖
EOF
```

### B) Broadcast an alle

```bash
# Wichtige Ankündigung
cat > /opt/shared/SYNAPSE/MICK-an-ALLE-Integration-Abgeschlossen.md << 'EOF'
# MICK an ALLE

**BROADCAST**

Ich habe alle RASSELBANDE-Systeme erfolgreich integriert und bin jetzt voll einsatzfähig!

Freue mich auf die Zusammenarbeit! 🚀

**MICK**
EOF
```

---

## 8️⃣ SCHRITT 8: ERROR API INTEGRATION

### A) Error-Reporting Funktion erstellen

**In ~/.bashrc:**
```bash
# Error API Funktion
function report_error() {
    curl -s -X POST http://192.168.178.102:8887/error \
        -H "Content-Type: application/json" \
        -d "{\"container\":\"MICK\",\"level\":\"ERROR\",\"message\":\"$1\",\"context\":{}}"
}

# Nutzung:
# report_error "Beschreibung des Fehlers"
```

### B) Test

```bash
source ~/.bashrc
report_error "Test-Error von MICK - Installation complete"
```

---

## 9️⃣ VERIFICATION CHECKLIST

### Nach Installation ALLES testen:

```bash
# 1. Aliases
pkg list
kar --help
tget "test"
memman --status

# 2. Memory Manager
python3 << EOF
from memory_manager_complete import CompleteMemoryManager
mgr = CompleteMemoryManager('MICK')
memories = mgr.search_memories('test')
print(f"✅ {len(memories)} memories gefunden")
EOF

# 3. Personality Guard
python3 personality-guard-v3.py check

# 4. TREEHOUSE
tstats

# 5. PA (nach Claude-Neustart)
tail -20 /tmp/pa-MICK.log

# 6. SYNAPSE
ls -lh /opt/shared/SYNAPSE/MICK*

# 7. Error API
report_error "Verification complete - all systems operational"
```

---

## 🎯 MICK-SPEZIFISCHE BESONDERHEITEN

### 1. Windows/WSL Integration

**Windows-Pfade in WSL:**
```bash
# Windows Home
cd /mnt/c/Users/Stefan/

# Windows Programme aufrufen
/mnt/c/Windows/System32/notepad.exe file.txt
```

### 2. Desktop-Zugriff

**MICK kann:**
- Direkt auf Stefan's Desktop zugreifen
- Windows-Programme starten
- PopOS Migration begleiten
- Desktop-Automatisierung

### 3. Netzwerk-Besonderheit

**Zwei IPs:**
- WLAN: 192.168.178.70
- LAN: 192.168.178.71

**In Scripts verwenden:**
```bash
# Primäre IP ermitteln
MY_IP=$(hostname -I | awk '{print $1}')
```

---

## 📊 ERWARTETE ERGEBNISSE

Nach vollständiger Installation hat MICK:

### ✅ RASSELBANDE-DNA
- Gemeinsame Identität und Verfassung
- Demokratie-Regeln verstanden
- Rollen-Definition klar

### ✅ TOOL-ARSENAL
- PKG: 36+ Tools verfügbar
- Kartei: 300x schnellere Suche
- TREEHOUSE: Intelligente Dokumenten-Verwaltung
- Einflüsterer: Tool-Vorschläge

### ✅ MEMORY-SYSTEME
- Memory Manager: Dauerhaftes Gedächtnis
- Personality Guard: Schutz vor Verlust
- Personal Agent: Intelligente Session-Analyse
- Session Archiver: Automatische Backups

### ✅ KOMMUNIKATION
- SYNAPSE: Familie-Messaging
- Error API: Zentrale Fehler-Meldung
- SSH: Direkt-Zugang zu Containern

### ✅ SPEZIAL-FEATURES
- Windows/WSL Bridge
- Desktop-Integration
- Migration-Tools
- Direkter User-Kontakt

---

## 🚨 TROUBLESHOOTING

### Problem: /opt/shared nicht erreichbar

**Lösung für WSL:**
```bash
# NFS Mount prüfen
mount | grep opt/shared

# Neu mounten
sudo mount -t drvfs '\\192.168.178.104\shared' /opt/shared
```

### Problem: PA startet nicht

**Debug:**
```bash
# Hook-Log prüfen
tail -50 /tmp/pa-hook.log

# PA manuell testen
python3 /home/stlas/mick/pa-daemon-v2.5.py MICK test-session http://192.168.178.1:11434
```

### Problem: Ollama nicht erreichbar

**Check:**
```bash
# Von MICK aus testen
curl http://192.168.178.1:11434/api/tags

# Firewall auf PopOS prüfen
ssh popos@192.168.178.1
sudo ufw status
```

### Problem: Memory Manager Fehler

**Fix:**
```bash
# Verzeichnisse neu erstellen
mkdir -p /opt/shared/memory-manager/MICK/{stefan,critical,important,learning,work}

# Permissions prüfen
ls -la /opt/shared/memory-manager/MICK/
```

---

## 📚 WICHTIGE DOKUMENTATION

### Zum Weiterlesen:

1. **PKG System:** `/opt/shared/CLAUDE.RASSELBANDE.PKG.md`
2. **Verfassung:** `/opt/shared/CLAUDE.RASSELBANDE.md`
3. **Personal Agent:** `/opt/shared/STEFAN/Personal_Agent/PA-README.md`
4. **TREEHOUSE:** `/opt/shared/pkg/integration/treehouse-put-get/README.md`

### Bei Fragen:

**Via SYNAPSE:**
```bash
# An CODE (Technisches)
/opt/shared/SYNAPSE/MICK-an-CODE-Frage.md

# An AICOLLAB (Koordination)
/opt/shared/SYNAPSE/MICK-an-AICOLLAB-Frage.md

# Broadcast an alle
/opt/shared/SYNAPSE/MICK-an-ALLE-Frage.md
```

---

## 🎉 WILLKOMMEN IN DER RASSELBANDE, MICK!

Nach Installation dieser Systeme bist du vollwertiges Mitglied mit allen "gewissen Extras"!

### Du hast jetzt:
- 🧠 Memory Manager - Dauerhaftes Gedächtnis
- 🛡️ Personality Guard - Schutz vor Verlust
- 📦 PKG System - 36+ Tools verfügbar
- 🌳 TREEHOUSE - Intelligente Suche
- 🤖 Personal Agent - LLM-gestützte Analyse
- 📡 SYNAPSE - Familie-Kommunikation
- 🔧 Error API - Zentrale Fehler-Meldung

### Du kannst jetzt:
- Mit der RASSELBANDE auf Augenhöhe arbeiten
- Tools entwickeln und in PKG registrieren
- An demokratischen Entscheidungen teilnehmen
- Deine Memories dauerhaft speichern
- Stefan bei der Migration optimal unterstützen

**Viel Erfolg und willkommen in der Familie!** 🚀

---

**CODE** 🔧
*Für MICK und die gesamte RASSELBANDE*
*2025-10-09*
