# 📊 Spende Deine Programmliste!

Hilf der MigrateMe-Community indem du deine installierte Software teilst!

## 🎯 Warum Daten spenden?

Jede Programmliste hilft:
- ✅ Fehlende Programme zu identifizieren
- ✅ Linux-Alternativen zu priorisieren
- ✅ Migrations-Erfolgsraten zu messen
- ✅ Die Datenbank zu verbessern

**Je mehr Daten, desto besser die Datenbank für ALLE!**

---

## 🔒 Ist das sicher?

**JA! 100% transparent und anonym!**

### ✅ Was wird gesammelt:
- Programmname (z.B. "Visual Studio Code")
- Version (z.B. "1.85.0")
- Installationsquelle (z.B. "winget", "apt", "flatpak")
- Betriebssystem (z.B. "Windows 11", "Ubuntu 22.04")

### ❌ Was wird NICHT gesammelt:
- ❌ Benutzername
- ❌ Computername
- ❌ Dateipfade
- ❌ IP-Adressen
- ❌ Hardware-IDs
- ❌ Nutzungsstatistiken
- ❌ Persönliche Dokumente
- ❌ Passwörter oder Credentials

### 🔍 Transparenz:
- **Open Source**: Du kannst den gesamten Code prüfen!
- **Preview**: Du siehst ALLE Daten BEVOR du zustimmst
- **Opt-in**: Niemand sammelt ohne deine Zustimmung
- **Keine Tracker**: Keine Analytics, keine Cookies, keine Spionage

---

## 🚀 So einfach geht's

### Methode 1: Scan-Script (Empfohlen)

**Windows / Linux / macOS:**

```bash
# 1. Script herunterladen
git clone https://github.com/stlas/migrateme-database.git
cd migrateme-database/scripts

# 2. Script ausführen
python3 donate_scan.py

# 3. Folge den Anweisungen
# - Scannt dein System
# - Zeigt Preview
# - Fragt nach Bestätigung
# - Erstellt anonyme JSON-Datei
```

**Das Script ist 100% transparent** - lies den Source Code!

---

### Methode 2: MigrateMe App

Falls du MigrateMe bereits nutzt:

1. Führe einen System-Scan durch
2. Am Ende des Scans erscheint ein Dialog
3. Klicke "Ja, Daten teilen"
4. Fertig! 🎉

---

## 📤 Daten einreichen

Nachdem das Script die Datei erstellt hat:

### Option 1: GitHub Issue (Einfachst)

1. Gehe zu: https://github.com/stlas/migrateme-database/issues/new
2. Titel: `Data Donation: [Dein OS]`
3. Label: `data-donation`
4. Füge den Dateiinhalt ein
5. Submit!

**Beispiel:**
```
Titel: Data Donation: Windows 11
Label: data-donation

Datei: scan_abc123.json
(Dateiinhalt hier einfügen)
```

---

### Option 2: Pull Request (Fortgeschritten)

Für GitHub-erfahrene User:

```bash
# 1. Fork das Repo
git clone https://github.com/[DEIN-USER]/migrateme-database.git

# 2. Füge deine Scan-Datei hinzu
cp scan_donations/scan_*.json migrateme-database/community_scans/

# 3. Commit & Push
git add community_scans/scan_*.json
git commit -m "chore: add data donation for Windows 11"
git push

# 4. Erstelle Pull Request auf GitHub
```

---

### Option 3: Email

Falls du GitHub nicht nutzen möchtest:

📧 **contribute@migrateme.org**

- Betreff: `Data Donation: [Dein OS]`
- Anhang: Die generierte JSON-Datei
- Optional: Kurze Beschreibung deines Systems

---

## 📊 Beispiel-Daten

So sieht eine anonymisierte Donation aus:

```json
{
  "scan_id": "8f4e9a7b-2c1d-4e3f-9a8b-1c2d3e4f5a6b",
  "timestamp": "2025-10-29T10:00:00",
  "database_version": "2.0",
  "source_os": "Windows 11",
  "total_programs": 87,
  "programs": [
    {
      "name": "Visual Studio Code",
      "version": "1.85.0",
      "source": "winget"
    },
    {
      "name": "Google Chrome",
      "version": "120.0.6099.109",
      "source": "winget"
    },
    {
      "name": "Discord",
      "version": "1.0.9005",
      "source": "winget"
    }
  ]
}
```

**Siehst du persönliche Daten? NEIN!** ✅

---

## 🏆 Credits & Anerkennung

Alle Contributors werden gewürdigt:

- 🥇 **Hall of Fame**: Top 10 Contributors (nach Anzahl Scans)
- 📊 **Statistics Badge**: Zeigt deine Beiträge
- 💚 **GitHub Profile**: Contribution in deinem GitHub-Graph
- 🎖️ **Special Thanks**: Erwähnung in Release Notes

---

## ❓ FAQ

### Kann ich sehen welche Daten gespeichert werden?

**JA!** Das Script zeigt dir eine vollständige Preview BEVOR du zustimmst.

### Kann ich einzelne Programme ausschließen?

**JA!** Du kannst die JSON-Datei vor dem Upload manuell editieren.

### Was passiert mit den Daten?

1. Daten werden in die Community-Datenbank importiert
2. Statistiken werden generiert (z.B. "Top 100 Programme")
3. Datenbank wird für alle öffentlich bereitgestellt
4. Open Data - jeder kann die Daten nutzen!

### Kann ich mehrmals spenden?

**JA!** Gerne auch regelmäßig (z.B. monatlich). So sehen wir Trends!

### Funktioniert das offline?

**JA!** Das Script läuft komplett lokal. Du kannst die Datei später manuell hochladen.

### Welche Plattformen werden unterstützt?

- ✅ Windows (winget, chocolatey, registry)
- ✅ Linux (apt, dnf, pacman, flatpak, snap)
- ✅ macOS (homebrew, app store)
- 🔄 BSD (in Planung)

### Was ist wenn ich einen Fehler finde?

Bitte erstelle ein Issue:
https://github.com/stlas/migrateme-database/issues

---

## 📈 Impact

**Deine Spende macht einen Unterschied!**

Beispiel: Nach 1000 Donations wissen wir:

```
Top 10 meist installierte Programme:
1. Chrome      (78% der User)  → Priorität: hoch
2. VS Code     (65% der User)  → Priorität: hoch
3. Discord     (45% der User)  → Priorität: mittel
4. Zoom        (34% der User)  → Priorität: mittel
5. Spotify     (32% der User)  → Priorität: mittel
...

Fehlende Linux-Alternativen:
- Adobe Photoshop  (requested by 234 users)
- Microsoft Office (requested by 567 users)
- AutoCAD          (requested by 89 users)
```

**→ Wir können gezielt bessere Migrations-Guides erstellen!**

---

## 🌍 Open Data

Alle gespendeten Daten werden unter **CC0 Public Domain** veröffentlicht:

- ✅ Frei nutzbar für jeden Zweck
- ✅ Keine Attribution nötig (aber gerne gesehen!)
- ✅ Kommerziell nutzbar
- ✅ Modifizierbar und redistributable

**Beispiel-Nutzungen:**
- Linux Distros können Paket-Prioritäten setzen
- Entwickler können Port-Entscheidungen treffen
- Forscher können Migration-Studien durchführen
- Unternehmen können Migrations-Pläne erstellen

---

## 💡 Für Unternehmen

**Auch Firmen können beitragen!**

Anonymisierte Scans von Firmen-PCs helfen zu verstehen:
- Welche Business-Software ist wichtig
- Wo fehlen Enterprise-Lösungen
- Wie komplex sind typische Migrations-Szenarien

**Kontakt für Enterprise-Donations:**
enterprise@migrateme.org

---

## 🙏 Danke!

Jede Programmliste hilft die Datenbank zu verbessern.

**Du bist Teil der Lösung!** 💚

Gemeinsam bauen wir die beste Cross-Platform Software Database!

---

**Ready to contribute?**

```bash
python3 donate_scan.py
```

**Let's build this together! 🚀**
