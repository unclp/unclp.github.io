# Consolidated Update Roadmap

**Status:** Decision-oriented pre-consolidation
**Produktion:** nicht verändert
**Implementierungsfreigabe:** ausdrücklich erforderlich

## 1. Arbeitspaket P-00 — Quellabgleich und Registerverankerung

**Enthalten:** Entwicklungsranking und Codex-Auftragsregister vom 26.12.2026; Zuordnung von R-001 bis R-026; Zuordnung der 12 Themenbereiche und sechs Master-Arbeitspakete.

**Voraussetzungen:** beide Originaldateien; unveränderte Originalprüfung; Benennung von Position, Titel, Ziel, Artefakten und Status.

**Mehrwert:** verhindert erfundene Rankings und stellt die einzige belastbare Basis für alle folgenden Pakete bereit.

**Reihenfolge:** 1

**Prüfung:** 26 Positionen eindeutig abgeleitet; keine neue Position stillschweigend ergänzt; Originalhash oder unveränderter Ablageort dokumentiert.

**Entscheidung:** Peter Schmithuisen bestätigt Registerquelle und Zuordnung.

**Produktionswirkung:** keine.

## 2. Arbeitspaket P-01 — Master- und Bestandsschutzklärung

**Enthalten:** UPA-EOA-001, UPA-EDP-001, UNCLPI-STRAT-002, Website-Master V6/V7, alle zwölf QG und 640 EDP-Abnahmen.

**Voraussetzungen:** Originale; Versionsvergleich; Bestandsprotokoll.

**Mehrwert:** verhindert Versionskonflikte und schützt bestehende Standards und Abnahmen.

**Reihenfolge:** 2

**Prüfung:** Geltende Dokumente benannt; V6/V7 offen, konfliktär oder zusammengeführt ausgewiesen; 640 Abnahmen vollständig unverändert; QG-01 bis QG-12 vollständig erhalten.

**Entscheidung:** verbindliche Master-Version und Geltungsbereich festlegen; keine Freigabe implizieren.

**Produktionswirkung:** keine.

## 3. Arbeitspaket P-02 — Quality-Gate-Abschluss

**Enthalten:** UPA-QRE-001 und die zwölf bestehenden QG.

**Voraussetzungen:** Live-Browser, Accessibility, Motion, SEO, Security/Privacy, Smoke-Testscope und human acceptance.

**Mehrwert:** macht bestehende technische Leistungen abnahmefähig und erzeugt wiederverwendbare Prüflogik.

**Reihenfolge:** 3

**Prüfung:** QG-01 bis QG-12 einzeln nachgewiesen; Browser-/Device-/Assistive-/Live-SEO-Evidenz; PR #13/#1 Abhängigkeiten separat geprüft.

**Entscheidung:** QG-Status und Release-Approval bleiben bei Peter Schmithuisen.

**Produktionswirkung:** keine; kein Deployment und kein Merge.

## 4. Arbeitspaket P-03 — Datenschutz-/Consent-Konsolidierung

**Enthalten:** UPA-WTA-001 / PR #13.

**Voraussetzungen:** Rechts-/Datenschutzprüfung, finale Mehrsprachen-Datenschuttexte, freiwillige Einwilligung/Widerruf, Backend-/Browser-Tests, Kostenprüfung.

**Mehrwert:** vereint Analytics-Vorarbeit mit bestehenden QG statt neue Doppelstrukturen aufzubauen.

**Reihenfolge:** 4

**Prüfung:** Client und Collector deaktiviert bis Freigabe; realer Testbestand; Auth-/Consent-/Revocation-Nachweise; keine laufenden oder neuen Kosten.

**Entscheidung:** keine Aktivierung, kein Merge und keine Providerbindung ohne ausdrückliche menschliche Freigabe.

**Produktionswirkung:** keine.

## 5. Arbeitspaket P-04 — SEO-/Website-Konsolidierung

**Enthalten:** SEO-Basis / PR #1 und Website-Master-Abklärung.

**Voraussetzungen:** Master-Versionsentscheidung, Live-SEO-/Search-Daten, Sprach-/Indexierungsfreigabe.

**Mehrwert:** verhindert widersprüchliche Änderungen an `index.html` und anderen Sprachseiten.

**Reihenfolge:** 5

**Prüfung:** keine unbeabsichtigte Indexierung; historische Sitemap-/Robots-Aussagen korrigiert; Language-Alternates und Metadaten getestet.

**Entscheidung:** Link/SEO-Launch separat genehmigen.

**Produktionswirkung:** keine.

## 6. Arbeitspaket P-05 — Enterprise-Pilot-Vorbereitung

**Enthalten:** WF-01 und nur davon abgeleitete Enterprise-Pilotvorbereitung.

**Voraussetzungen:** Quellabgleich, Master-Klarheit, Bestandsschutz, QG-Abschluss und ausdrückliche Pilotfreigabe.

**Mehrwert:** bereitet den einzigen vorgesehenen ersten Enterprise-Pilot ohne Parallelpilot vor.

**Reihenfolge:** 6

**Prüfung:** WF-01 bleibt einziges erstes Pilotmodell; keine Aktivierung weiterer Piloten; 640 EDP-Abnahmen und UPA-EDP-001 unverändert.

**Entscheidung:** Pilotfreigabe ausschließlich menschlich.

**Produktionswirkung:** keine.

## 7. Priorisierungsregel

1. Quelle sichern.
2. Bestände schützen.
3. Nachweise schließen.
4. Datenschutz-/SEO-Abhängigkeiten entschärfen.
5. Enterprise-Pilot nur nach Freigabe vorbereiten.

Keine neue laufende Kosten, Veröffentlichung, Produktfreigabe oder Implementierungsfreigabe erfolgt durch diese Roadmap.
