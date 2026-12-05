"""Muster-SiGe-Plan (BauKG § 7) für ein Einfamilienhaus als Word-Vorlage.
Gelb markierte [Platzhalter] je Auftrag ersetzen. Aufruf: python3 build_sige.py  -> SiGe-Plan_Muster_EFH.docx
"""
import os
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_COLOR_INDEX, WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_ORIENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

HIER = os.path.dirname(os.path.abspath(__file__))
GRUEN = RGBColor(0x1F, 0x5F, 0x3F)

doc = Document()
st = doc.styles["Normal"]; st.font.name = "Calibri"; st.font.size = Pt(10.5)
for s in ("Heading 1", "Heading 2"):
    doc.styles[s].font.color.rgb = GRUEN; doc.styles[s].font.name = "Calibri"
sec = doc.sections[0]
sec.left_margin = sec.right_margin = Cm(2); sec.top_margin = sec.bottom_margin = Cm(1.8)


def absatz(text, bold=False):
    """Text mit [Platzhaltern] -> Platzhalter gelb markiert."""
    p = doc.add_paragraph()
    for i, teil in enumerate(text.replace("]", "[").split("[")):
        if not teil:
            continue
        r = p.add_run(f"[{teil}]" if i % 2 else teil); r.bold = bold
        if i % 2:
            r.font.highlight_color = WD_COLOR_INDEX.YELLOW
    return p


def schattieren(cell, farbe):
    tcPr = cell._tc.get_or_add_tcPr(); shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear"); shd.set(qn("w:color"), "auto"); shd.set(qn("w:fill"), farbe); tcPr.append(shd)


def tabelle(kopf, zeilen, breiten=None):
    t = doc.add_table(rows=1, cols=len(kopf)); t.style = "Table Grid"
    for c, h in zip(t.rows[0].cells, kopf):
        c.text = ""; r = c.paragraphs[0].add_run(h); r.bold = True; r.font.color.rgb = RGBColor(255, 255, 255)
        schattieren(c, "1F5F3F")
    for z in zeilen:
        cells = t.add_row().cells
        for c, v in zip(cells, z):
            c.text = ""
            for i, teil in enumerate(str(v).replace("]", "[").split("[")):
                if teil:
                    r = c.paragraphs[0].add_run(f"[{teil}]" if i % 2 else teil)
                    if i % 2:
                        r.font.highlight_color = WD_COLOR_INDEX.YELLOW
    for row in t.rows:
        for c in row.cells:
            for p in c.paragraphs:
                for r in p.runs:
                    r.font.size = Pt(9)
        if breiten:
            for c, b in zip(row.cells, breiten):
                c.width = Cm(b)
    doc.add_paragraph()
    return t


# ---------- Deckblatt ----------
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("\n\nSicherheits- und Gesundheitsschutzplan\n(SiGe-Plan)"); r.bold = True; r.font.size = Pt(24); r.font.color.rgb = GRUEN
p = doc.add_paragraph("gemäß § 7 Bauarbeitenkoordinationsgesetz (BauKG)"); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
doc.add_paragraph()
tabelle(["Angabe", "Inhalt"], [
    ("Bauvorhaben", "[Neubau Einfamilienhaus mit Keller]"),
    ("Baustelle (Adresse, Grundstück)", "[Straße Nr., PLZ Ort, Gst.-Nr., KG]"),
    ("Bauherr", "[Name, Anschrift, Telefon]"),
    ("Planungskoordinator", "[Name, Firma, Telefon, E-Mail]"),
    ("Baustellenkoordinator", "[Name, Firma, Telefon, E-Mail]"),
    ("Erstellt von", "[Freudenthaler BAU GmbH, Baumeister]"),
    ("Geplante Bauzeit", "[TT.MM.JJJJ] bis [TT.MM.JJJJ]"),
    ("Version / Stand", "[1.0] vom [TT.MM.JJJJ]"),
], [6, 11])
absatz("Dieser SiGe-Plan ist vor Eröffnung der Baustelle zu erstellen, auf der Baustelle aufzulegen und bei Änderungen "
       "des Bauablaufs vom Baustellenkoordinator fortzuschreiben. Alle Arbeitgeber auf der Baustelle sind über ihn zu informieren.")
doc.add_page_break()

# ---------- 1 Allgemeines ----------
doc.add_heading("1  Allgemeine Angaben", 1)
doc.add_heading("1.1  Beschreibung des Bauvorhabens", 2)
absatz("[Einfamilienhaus, Keller in Stahlbeton, Erdgeschoß und Obergeschoß in Ziegelmauerwerk, Stahlbetondecken, "
       "Satteldach in Holz mit Ziegeldeckung, Wohnfläche ca. 160 m². Grundstück eben/Hanglage, Zufahrt über ...]")
doc.add_heading("1.2  Beteiligte Unternehmen", 2)
tabelle(["Gewerk", "Firma", "Ansprechperson / Telefon", "Zeitraum"], [
    ("Baumeister (Erdarbeiten, Rohbau)", "[ ]", "[ ]", "[KW .. – KW ..]"),
    ("Gerüstbau", "[ ]", "[ ]", "[ ]"), ("Zimmerer", "[ ]", "[ ]", "[ ]"),
    ("Dachdecker / Spengler", "[ ]", "[ ]", "[ ]"), ("Fenster / Türen", "[ ]", "[ ]", "[ ]"),
    ("Elektro", "[ ]", "[ ]", "[ ]"), ("Heizung / Sanitär / Lüftung", "[ ]", "[ ]", "[ ]"),
    ("Estrich", "[ ]", "[ ]", "[ ]"), ("Innenputz / Fassade", "[ ]", "[ ]", "[ ]"),
    ("Fliesenleger", "[ ]", "[ ]", "[ ]"), ("Maler", "[ ]", "[ ]", "[ ]"), ("Außenanlagen", "[ ]", "[ ]", "[ ]"),
], [5, 4, 5, 3])
doc.add_heading("1.3  Rechtsgrundlagen (Auswahl)", 2)
for t in ["Bauarbeitenkoordinationsgesetz (BauKG)", "ArbeitnehmerInnenschutzgesetz (ASchG)", "Bauarbeiterschutzverordnung (BauV)",
          "Arbeitsmittelverordnung (AM-VO)", "Arbeitsstättenverordnung (AStV), soweit anwendbar",
          "Verordnung über die Gesundheitsüberwachung, Grenzwerteverordnung, ÖNORMEN und Herstellerangaben"]:
    doc.add_paragraph(t, style="List Bullet")

# ---------- 2 Baustelleneinrichtung ----------
doc.add_page_break(); doc.add_heading("2  Baustelleneinrichtung und Notfall", 1)
tabelle(["Einrichtung", "Festlegung", "Zuständig"], [
    ("Zufahrt, Verkehrswege", "[Zufahrt über ..., Wendemöglichkeit, Verkehrswege frei und tragfähig halten]", "[Baumeister]"),
    ("Lagerflächen", "[Lage laut Baustelleneinrichtungsplan; Abstand zu Baugrubenrand mind. 1 m (bzw. lt. Statik)]", "[jeweiliges Gewerk]"),
    ("Baustromverteiler", "[Standort ..., mit FI-Schutzschalter, Prüfung vor Inbetriebnahme]", "[Elektro / Baumeister]"),
    ("Sanitär, Aufenthalt", "[WC-Kabine, Waschgelegenheit, Unterkunft/Container]", "[Baumeister]"),
    ("Erste Hilfe", "[Verbandkasten im Container; Ersthelfer: Name je Firma]", "[jede Firma]"),
    ("Brandschutz", "[Feuerlöscher (PG 6) bei Heißarbeiten, Brandwache nach Schweiß-/Flämmarbeiten]", "[ausführendes Gewerk]"),
    ("Abfall", "[Container getrennt nach Baurestmassen, Holz, Metall, Kunststoff]", "[Baumeister]"),
], [4, 9, 4])
doc.add_heading("Notrufnummern", 2)
tabelle(["Notruf", "Nummer"], [("Rettung", "144"), ("Feuerwehr", "122"), ("Polizei", "133"), ("Euro-Notruf", "112"),
                               ("Vergiftungsinformation", "01 406 43 43"), ("Nächstes Krankenhaus", "[Name, Adresse, Fahrzeit]"),
                               ("Baustellenkoordinator", "[Telefon]")], [8, 9])

# ---------- 3 Gefahrenermittlung ----------
sec2 = doc.add_section(); sec2.orientation = WD_ORIENT.LANDSCAPE
sec2.page_width, sec2.page_height = sec.page_height, sec.page_width
doc.add_heading("3  Bauablauf, Gefahren und Schutzmaßnahmen je Gewerk", 1)
absatz("Werte (Tiefen, Höhen, Abstände) vor Abgabe gegen die aktuelle Fassung der BauV prüfen und an die Baustelle anpassen.")
G = [
    ("1 Baustelleneinrichtung", "Aufstellen Container, Bauzaun, Baustrom",
     "Anfahren durch Fahrzeuge, elektrischer Schlag", "Einweiser beim Rückwärtsfahren; Baustromverteiler mit FI, nur geprüfte Kabel", "Baumeister"),
    ("2 Erdarbeiten, Baugrube", "Aushub Keller, Künetten für Kanal und Leitungen",
     "Verschüttung, Absturz in Baugrube, Leitungsschaden", "Künetten und Gruben über 1,25 m Tiefe abböschen oder verbauen; Leitungsauskunft vor Aushub; "
     "Absturzsicherung am Grubenrand; Aufenthalt im Schwenkbereich des Baggers verboten", "Baumeister"),
    ("3 Rohbau Keller", "Fundament, Bodenplatte, Kellerwände Stahlbeton",
     "Absturz, Schalungseinsturz, Zement (Hautschäden), Kranlasten", "Seitenschutz an Schalungen ab 2 m; Schalungen nach Herstellerangabe; "
     "Handschuhe und Schutzbrille; Lasten nur mit geprüften Anschlagmitteln, kein Aufenthalt unter Last", "Baumeister"),
    ("4 Rohbau EG/OG, Decken", "Mauerwerk, Deckenschalung, Bewehrung, Betonieren",
     "Absturz an Deckenrändern und Öffnungen, herabfallende Teile", "Deckenränder mit Seitenschutz; Öffnungen tragfähig abdecken und kennzeichnen; "
     "Schutzhelm; Arbeitsgerüst bei Mauerwerk über 2 m", "Baumeister"),
    ("5 Gerüst", "Auf-, Um- und Abbau Fassadengerüst",
     "Absturz, Einsturz, Fremdbenutzung", "Aufbau nur durch Fachfirma nach Aufbauanleitung; Freigabe und Kennzeichnung; "
     "Prüfung nach Aufbau und regelmäßig; Änderungen nur durch Gerüster", "Gerüstbau"),
    ("6 Zimmerer, Dachstuhl", "Abbund, Aufstellen Dachstuhl, Schalung",
     "Absturz vom Dach und Traufe, Kranlasten", "Dachfanggerüst bzw. Seitenschutz an der Traufe; Anseilschutz wo kein kollektiver Schutz möglich; "
     "Kranarbeiten mit Einweiser", "Zimmerer"),
    ("7 Dachdecker, Spengler", "Lattung, Eindeckung, Rinnen, ggf. Löten",
     "Absturz, Durchsturz, Brand", "Dachschutzblende/Fanggerüst bleibt bis Abschluss; Feuerlöscher bei Heißarbeiten; Material gesichert lagern", "Dachdecker"),
    ("8 Fenster, Türen", "Einbau Fenster und Haustür", "Absturz durch Öffnungen, schwere Lasten",
     "Absturzsicherung erst unmittelbar vor Einbau entfernen und danach wieder herstellen; Hebehilfen", "Fensterbau"),
    ("9 Elektro, HSL", "Leitungen, Schlitze, Bohrungen, Installation",
     "Staub (Quarz), Lärm, elektrischer Schlag, Leitern", "Schlitzen mit Absaugung; Gehörschutz; spannungsfrei arbeiten; nur geeignete Leitern/Podeste", "Elektro, HSL"),
    ("10 Estrich", "Einbringen Estrich, Pumpe", "Schlauchschlag, Verkehr im Haus", "Pumpe gesichert; Bereiche absperren; Betretungsverbot während Aushärtung", "Estrich"),
    ("11 Putz, Fassade", "Innenputz, Wärmedämmung, Außenputz", "Absturz vom Gerüst, Kalk/Zement (Augen)",
     "Gerüst nur bestimmungsgemäß, keine Eingriffe; Schutzbrille beim Verputzen", "Putzer"),
    ("12 Fliesen, Maler", "Verlegen, Schneiden, Spachteln, Streichen", "Staub, Lösemittel, Leitern",
     "Nassschnitt oder Absaugung; lösemittelfreie Produkte bevorzugen, lüften; Podestleitern", "Fliesen, Maler"),
    ("13 Außenanlagen", "Hinterfüllung, Drainage, Pflaster", "Verschüttung, Maschinen",
     "Hinterfüllen lagenweise; Arbeitsbereich Maschine absperren", "Baumeister / Garten"),
]
tabelle(["Gewerk / Phase", "Tätigkeit", "Gefahren", "Schutzmaßnahmen", "Zuständig"],
        [list(g) for g in G], [3.5, 4.5, 4.5, 10, 3])

doc.add_heading("4  Gleichzeitige und aufeinanderfolgende Arbeiten", 1)
tabelle(["Situation", "Gefährdung", "Koordinationsmaßnahme"], [
    ("Dachdecker und Fassade/Putz gleichzeitig", "herabfallende Teile auf Gerüst", "zeitlich trennen oder Schutzdach; Abstimmung durch Baustellenkoordinator"),
    ("Kranarbeiten über anderen Gewerken", "Lasten über Personen", "Schwenkbereich absperren, Hubarbeiten ankündigen"),
    ("Elektro/HSL während Estrich", "Betreten frischer Flächen, Stolpern", "Reihenfolge laut Bauzeitplan, Freigabe durch Bauleitung"),
    ("Mehrere Firmen auf dem Gerüst", "Eingriffe in Gerüst", "Änderungen nur durch Gerüstbauer, Mängel sofort melden"),
], [7, 7, 12])

doc.add_heading("5  Gemeinsam genutzte Schutzeinrichtungen", 1)
tabelle(["Einrichtung", "Errichtet von", "Instandhaltung / Prüfung", "Genutzt von"], [
    ("Fassadengerüst", "[Gerüstbau]", "[Gerüstbau, Prüfung nach Aufbau und regelmäßig]", "alle Gewerke"),
    ("Absturzsicherungen Decken, Öffnungen", "[Baumeister]", "[Baumeister; Entfernung nur mit Wiederherstellung]", "alle Gewerke"),
    ("Dachfanggerüst / Dachschutzblende", "[Gerüstbau/Zimmerer]", "[ ]", "Zimmerer, Dachdecker, Spengler"),
    ("Baustromverteiler", "[Elektro]", "[Elektro, Prüfung vor Inbetriebnahme]", "alle Gewerke"),
    ("Kran (falls vorhanden)", "[Baumeister]", "[Prüfung lt. AM-VO]", "Baumeister, Zimmerer"),
    ("Sanitär, Erste Hilfe", "[Baumeister]", "[Baumeister]", "alle Gewerke"),
], [6, 5, 9, 6])

doc.add_heading("6  Besonders gefährliche Arbeiten (§ 7 Abs. 2 BauKG)", 1)
tabelle(["Arbeit", "Auf dieser Baustelle?", "Maßnahmen"], [
    ("Gefahr des Verschüttetwerdens, Versinkens oder Absturzes (tiefe Gruben, große Höhen)", "[ja/nein]", "[siehe Abschnitt 3]"),
    ("Arbeiten mit gefährlichen chemischen oder biologischen Arbeitsstoffen", "[ja/nein]", "[ ]"),
    ("Arbeiten in der Nähe von Hochspannungsleitungen", "[ja/nein]", "[Abstand, Abschaltung mit Netzbetreiber]"),
    ("Gefahr des Ertrinkens", "[ja/nein]", "[ ]"),
    ("Brunnenbau, unterirdische Erdarbeiten, Tunnelbau", "[ja/nein]", "[ ]"),
    ("Arbeiten mit Sprengstoff", "[ja/nein]", "[ ]"),
    ("Auf- oder Abbau schwerer Fertigteile", "[ja/nein]", "[Montageanweisung, Kran, Absperrung]"),
], [12, 4, 10])

doc.add_heading("7  Fortschreibung", 1)
tabelle(["Version", "Datum", "Änderung", "Name"], [("1.0", "[ ]", "Erstellung", "[ ]"), ("", "", "", ""), ("", "", "", "")], [3, 4, 14, 5])
doc.add_heading("8  Kenntnisnahme", 1)
absatz("Die unterzeichnenden Unternehmen bestätigen, den SiGe-Plan erhalten zu haben und ihre Arbeitnehmer entsprechend zu unterweisen.")
tabelle(["Firma", "Name", "Datum", "Unterschrift"], [("", "", "", "")] * 6, [7, 6, 4, 9])

out = os.path.join(HIER, "SiGe-Plan_Muster_EFH.docx"); doc.save(out); print("ok", out)
