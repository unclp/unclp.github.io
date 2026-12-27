# XG-2026-001 · Free Tools — Website-Integration / CR-XG-WEB-001

**Stand:** 27.12.2026 · **Status:** PREVIEW / NOT RELEASED  
**Projekt:** persönliches kostenloses Weihnachtsgeschenk; Website dient als Zugang zur separaten Anwendung.  
**Repository:** unclp/unclp.github.io · **Branch:** feature/xg-2026-001-free-tools  
**Basis:** e4737b23a9f6034885bf43878d5b39101f87830b  
**Künftiger Pfad:** /free-tools/  
**Produkt-Repository:** https://github.com/unclp/seo-optimization-assistant

## Gebaut
- Isolierte deutschsprachige Unterseite mit nativer Website-Typografie, bestehenden Light-/Dark-Farben, responsivem Layout, persönlicher Widmung und Produkt-Entwicklungsstand.
- Keine Unternehmensmarke im Produktdarstellungsbereich; keine Software- oder Hochschulzugehörigkeit suggeriert.
- Zielumfang und Grenzen ausdrücklich als Entwicklungsziel; kein erfundener Prüfwert, keine unvalidierte Batch-Zusage.
- Hinweis auf ausstehenden Download statt Link zu nicht vorhandener Datei. Nur Link zum öffentlichen Entwicklungsrepository; kein Kontaktformular, keine Registrierung, kein Marketing, keine externen Skripte und keine Netzwerkverbindungen aus Skript. Gast bleibt frei, die Website oder GitHub über die Links aufzurufen. Keine Behauptung, dass GitHub Hosting keine eigenen technischen Logs erzeugt.
- Eigenständige CSP; lokale Theme-Lesung der vorhandenen Seiteneinstellung, Umschaltung ohne Speichern; Default Mobil Dark, sonst Light. Keine zusätzlichen Datenerhebungen.
- Kein neues Paid-Tool und keine laufenden Kosten aus der Unterseite.

## Geänderte / neue Dateien
- free-tools/index.html
- free-tools/style.css
- free-tools/theme.js
- tests/test_free_tools_preview.py
- tests/free_tools_theme.test.cjs
- docs/XG-2026-001_FREE_TOOLS_HANDOFF.md

Keine Änderung an index.html, übrigen Sprachversionen, sitemap.xml, robots.txt, bestehenden CSS-/JS-Dateien, Analytics-PRs oder Workflows.

## Nachweise / Testprotokoll
- Statische Preview-Gate-Tests: `python -m unittest discover -s tests -p test_free_tools_preview.py -v` — 3/3 PASS gegen aktuelle Kopien von index.html und sitemap.xml.
- Theme-Logik (Node VM, simulierte DOM- und Storage-Schnittstellen): `node --test tests/free_tools_theme.test.cjs` — 5/5 PASS; Desktop/Mobile/Tablet, bestehende Präferenz, fehlender Storage, Umschaltung ohne Storage-Writes.
- `node --check free-tools/theme.js` — PASS.
- HTML-Struktur und lokale Ziele: ein H1, eindeutige IDs, Datenschutz-/Kontaktanker in Basis-index.html vorhanden; PASS.
- 14 ausgewählte Text-/Flächen-Kontrastpaare rechnerisch geprüft; alle ≥ 4,5:1 (mind. 5,29:1). Keine vollständige WCAG-Abnahme behauptet.
- Browser-Render/End-to-End/Responsive Sichtprüfung: **BLOCKED**. Die lokale Chromium-Launcher-Datei zeigt auf eine nicht vorhandene Browser-Binary; Playwright konnte nicht starten. Keine Screenshots und kein Browser-PASS. Vor Freigabe auf realem Chromium/Firefox/Safari die Viewports 320/390/768/1440, Theme-Wechsel, Tastatur-/Skip-Link, CSP-Konsole, Netzwerkverhalten und Text-/Layout-Grenzen prüfen.
- Bestehendes UPA-QRE-001-Gate: Diagnostik erwartet hartcodiert den Branch feature/upa-qre-001; eine neue PR nach main löst den Workflow aus und würde diese Branch-Prüfung nicht erfüllen. Nicht pauschal als PASS ausweisen, keine CI-Änderung oder Merge. PR erst nach koordiniertem Quality-Gate-Review bzw. angepasster Freigabestrategie.
- Produkt selbst: NOT TESTED IN THIS WORK PACKAGE. XG-2026-001-G11 weiterhin erforderlich.

## Release-Checkliste (separate Owner-Freigabe)
1. Echte XLSM-Software (ggf. genehmigtes lokales Bundle) nach vollständigem Produkt-Proof, Sicherheits-/Datenschutzprüfung, sicherem Windows-Download und G11-Freigabe verifizieren. Unterstützte Excel-/Hosting-Versionen und tatsächliche Funktionen belegen.
2. Exaktes geprüftes Release-Artefakt, SHA-256, Größe, Version und Download-URL in eigenständigem Produkt-Repository dokumentieren; keine Platzhalter-Links. Produktkosten = 0, vorhandene Excel-Lizenz ggf. notwendig.
3. Soll-Text gegen aktualisierte Promise-to-Evidence-Matrix abgleichen. Nur validierte Funktionen bewerben, Batch erst bei Nachweis aufnehmen. Download darf nur auf verfügbares tatsächliches Release zeigen. Vorher kein Downloadbutton.
4. Visuelle und technische Browserabnahme der Unterseite nachholen; Release-Guard-Test bewusst mit der genehmigten Änderung weiterentwickeln (nicht löschen, um einen künstlichen PASS zu erhalten).
5. Nach Owner-Freigabe koordinierte Navigation in Website-Master (inkl. offenen PRs auf index.html), tatsächliche Sprachversionen prüfen und ggf. übersetzen. Nur echte hreflang-Gegenstücke deklarieren. Für Indexierung noindex/nofollow erst nach Freigabe auf index,follow umstellen, dann Sitemap ergänzen; keine Indexierung vorher beantragen.
6. Review, getrennte Freigabe, Merge/Deployment nach bestehenden Standards und Live-Verifikation. Keine eigenständige Veröffentlichung, keine Änderungen an produktiver Website durch dieses Arbeitspaket. 

## Änderung und Governance
- Änderungs-ID: CR-XG-WEB-001 / LOG-XG-20261227-FREE-TOOLS.
- Nutzen: leicht auffindbarer Zugang zu kostenlosem Werkzeug; keine Kundenakquise.
- Abhängigkeit: Produkt-Release, unabhängige Browserprüfung, Koordination der Website-Master-PRs und QG-Branch-Konflikt.
- Änderungsstrategie: eigene CSS-/JS-Dateien; neue Werkzeuge später im selben Bereich ergänzen. Status- und Beschreibungstexte sind editierbar, Theme-Tokens stehen am Dateianfang. Neue Freigaben via CR, dokumentierte Tests und keine automatischen Release-/Tracking-Änderungen.
- Rücknahme: isolierten Branch nicht übernehmen bzw. nach autorisierter Veröffentlichung einen geprüften Revert-PR vorbereiten; kein direktes Überschreiben des produktiven Branches.
- Modell-/Agentenempfehlung Folgeschritte: Codex Coding-Modell Medium für Layout-/Textanpassungen und Migration; High für unabhängige Sicherheits-/Methodenfreigabe. Kein Persistent ohne begründete Notwendigkeit und vorhandenes Kontingent.
