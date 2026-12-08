// @ts-check
// Kompakter Lehrplan-Kontext (Österreich, Volksschule bis Matura). Wird als stabiler,
// gecachter Teil des System-Prompts mitgeschickt, damit die KI stufengerecht erklärt.
export const SCHULSTUFEN = [
  { id: 'vs', label: 'Volksschule (1.–4. Klasse)' },
  { id: 'sek1', label: 'Mittelschule / AHS-Unterstufe (5.–8. Schulstufe)' },
  { id: 'sek2', label: 'AHS-Oberstufe / BHS (9.–13. Schulstufe, Matura)' },
  { id: 'uni', label: 'Studium / Spezial' },
];

export const LEHRPLAN = `
LEHRPLAN-ÜBERSICHT ÖSTERREICH (Orientierung für stufengerechte Erklärungen)

VOLKSSCHULE (1.–4.)
- Mathematik: Zahlenraum bis 1.000.000, vier Grundrechnungsarten, schriftliches Rechnen (Dividieren mit Rest), Brüche (Halbe, Viertel), Maße (Länge, Masse, Zeit, Geld), Flächen/Umfang Rechteck, Sachaufgaben.
- Deutsch: Rechtschreibung (Groß/Klein, ss/ß, Dehnung), Wortarten (Nomen, Verb, Adjektiv), Satzglieder Subjekt/Prädikat, Zeitformen, Textsorten (Erzählung, Bericht).
- Sachunterricht: Natur, Körper, Österreich (Bundesländer), Jahreskreis, einfache Experimente.

SEKUNDARSTUFE I (5.–8.)
- Mathematik: Bruchrechnen, Dezimalzahlen, Prozent/Zinsen, negative Zahlen, Terme & Gleichungen (linear), Proportionalität, Pythagoras, Flächen & Volumen (Prisma, Zylinder, Kegel, Kugel), Statistik (Mittelwert, Median), lineare Funktionen.
- Deutsch: Satzarten, Kommasetzung, Fälle, Aktiv/Passiv, Konjunktiv (indirekte Rede), Erörterung, Inhaltsangabe, Charakteristik.
- Englisch: Tenses (Present/Past/Future, Perfect, Progressive), if-clauses I–II, passive, reported speech, Vokabel und Textverständnis (GERS A2–B1).
- Physik: Mechanik (Geschwindigkeit, Kraft, Arbeit, Leistung), Druck, Wärmelehre, Optik, Elektrizität (Ohmsches Gesetz).
- Chemie: Stoffe & Gemische, Atommodell, Periodensystem, Ionen- und Atombindung, einfache Reaktionsgleichungen, Säuren/Basen.
- Biologie: Zelle, Mensch (Organe), Ökologie, Pflanzen, Tiere. Geschichte, Geografie & Wirtschaftskunde: Antike bis 20. Jh., Klima, Bevölkerung, Wirtschaft.
- Latein (AHS ab 7.): Deklinationen, Konjugationen, AcI, Übersetzung einfacher Texte.

SEKUNDARSTUFE II (9.–13., Matura / Reife- und Diplomprüfung)
- Mathematik (SRDP-Grundkompetenzen): Algebra & Gleichungssysteme, Funktionen (linear, quadratisch, Potenz, Polynom, exponentiell, Winkelfunktionen), Folgen & Reihen, Differentialrechnung (Ableitung, Extremwerte, Kurvendiskussion), Integralrechnung (Stammfunktion, Flächen), Vektoren (2D/3D, Geraden, Ebenen), Wahrscheinlichkeit & Statistik (Binomialverteilung, Normalverteilung, Konfidenzintervall), komplexe Zahlen (BHS), Finanzmathematik (BHS: Rente, Kredit, Investition).
- Deutsch: Textinterpretation, Erörterung, Kommentar, Leserbrief, Meinungsrede, Literaturepochen.
- Englisch/Französisch/Spanisch/Italienisch: B1–B2, Essay, Article, Report, Grammatik.
- Physik: Kinematik, Dynamik, Energieerhaltung, Schwingungen & Wellen, E-Felder, Induktion, Quanten- & Atomphysik, Relativität (Grundlagen).
- Chemie: Stöchiometrie (Mol, Konzentration), Gleichgewicht, pH, Redox, organische Chemie (Stoffklassen, Reaktionsmechanismen).
- Biologie: Genetik, Evolution, Neurobiologie, Immunsystem, Ökologie.
- Informatik: Algorithmen, Python/Java-Grundlagen, Datenbanken (SQL), Zahlensysteme.
- Rechnungswesen (HAK): Buchhaltung, Bilanz, Kostenrechnung. Latein: Originallektüre, Stilmittel.

STUDIUM / SPEZIAL: alles darüber hinaus (höhere Analysis, lineare Algebra, Statik, technische Mechanik, Programmierprojekte, wissenschaftliche Texte).
`.trim();
