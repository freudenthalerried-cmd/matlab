"""Erzeugt zwei weitere Bau-Vorlagen: Preisspiegel und Bauzeitenplan (Gantt).
Aufruf: python3 build_vorlagen2.py <ausgabeordner>
"""
import sys, datetime as dt
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.formatting.rule import FormulaRule
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.utils import get_column_letter as L

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
GRUEN = PatternFill("solid", fgColor="1F5F3F")
HELL = PatternFill("solid", fgColor="E8F2EC")
GELB = PatternFill("solid", fgColor="FFF4CC")
BEST = PatternFill("solid", fgColor="C6EFCE")
WEISS = Font(color="FFFFFF", bold=True)
DUENN = Side(style="thin", color="B7C4BC")
RAHMEN = Border(left=DUENN, right=DUENN, top=DUENN, bottom=DUENN)
EUR = '#,##0.00 "€"'


def kopf(ws, titel, breite):
    ws["A1"] = titel
    ws["A1"].font = Font(size=16, bold=True, color="1F5F3F")
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=breite)
    for r, lab in enumerate(["Projekt:", "Bauherr:", "Erstellt von / am:"], start=2):
        ws.cell(r, 1, lab).font = Font(bold=True)
        ws.merge_cells(start_row=r, start_column=2, end_row=r, end_column=min(breite, 6))
        for c in range(2, min(breite, 6) + 1):
            ws.cell(r, c).fill = GELB


def preisspiegel():
    wb = Workbook(); ws = wb.active; ws.title = "Preisspiegel"
    kopf(ws, "Preisspiegel / Angebotsvergleich", 11)
    # Bieternamen Zeile 6, Spaltenköpfe Zeile 7
    for i, col in enumerate([5, 7, 9]):
        ws.cell(6, col, f"Bieter {i + 1}").fill = GELB
        ws.merge_cells(start_row=6, start_column=col, end_row=6, end_column=col + 1)
        ws.cell(6, col).alignment = Alignment(horizontal="center")
        ws.cell(6, col).font = Font(bold=True)
    ws.cell(5, 5, "Firmennamen in die gelben Felder eintragen:").font = Font(italic=True, color="5B6560")
    heads = ["Pos.", "Leistung", "Einheit", "Menge", "EP netto", "GP netto", "EP netto", "GP netto", "EP netto", "GP netto", "Günstigster"]
    for c, h in enumerate(heads, 1):
        x = ws.cell(7, c, h); x.fill = GRUEN; x.font = WEISS; x.alignment = Alignment(horizontal="center", wrap_text=True); x.border = RAHMEN
    first, last = 8, 57
    dv = DataValidation(type="list", formula1='"m,m²,m³,Stk,kg,t,h,psch,lfm"', allow_blank=True)
    ws.add_data_validation(dv)
    for r in range(first, last + 1):
        ws.cell(r, 1, r - first + 1)
        dv.add(ws.cell(r, 3))
        for ep, gp in ((5, 6), (7, 8), (9, 10)):
            ws.cell(r, gp, f'=IF(OR(D{r}="",{L(ep)}{r}=""),"",D{r}*{L(ep)}{r})')
            ws.cell(r, ep).number_format = EUR; ws.cell(r, gp).number_format = EUR
        ws.cell(r, 11, f'=IF(COUNT(F{r},H{r},J{r})=0,"",IF(F{r}=MIN(F{r},H{r},J{r}),$E$6,IF(H{r}=MIN(F{r},H{r},J{r}),$G$6,$I$6)))')
        for c in range(1, 12):
            ws.cell(r, c).border = RAHMEN
            if c in (2, 3, 4, 5, 7, 9):
                ws.cell(r, c).fill = HELL if r % 2 else PatternFill()
    for gp in ("F", "H", "J"):
        ws.conditional_formatting.add(f"{gp}{first}:{gp}{last}", FormulaRule(
            formula=[f'AND({gp}{first}<>"",{gp}{first}=MIN($F{first},$H{first},$J{first}))'], fill=BEST))
    s = last + 2
    rows = [("Summe netto", lambda g: f"=SUM({g}{first}:{g}{last})"),
            ("Nachlass in %", None),
            ("Netto nach Nachlass", lambda g: f"={g}{s}*(1-{g}{s + 1})"),
            ("USt. 20 %", lambda g: f"={g}{s + 2}*0.2"),
            ("Brutto", lambda g: f"={g}{s + 2}+{g}{s + 3}"),
            ("Rang", lambda g: f'=IF({g}{s + 2}=0,"",RANK({g}{s + 2},($F${s + 2},$H${s + 2},$J${s + 2}),1))')]
    for i, (lab, f) in enumerate(rows):
        r = s + i
        ws.cell(r, 4, lab).font = Font(bold=True)
        for g in ("F", "H", "J"):
            c = ws[f"{g}{r}"]
            if f: c.value = f(g)
            else: c.value = 0; c.fill = GELB
            c.number_format = '0.0%' if lab.startswith("Nachlass in") else ("0" if lab == "Rang" else EUR)
            c.border = RAHMEN; c.font = Font(bold=lab in ("Brutto", "Rang"))
    ws.cell(s + 7, 4, "Hinweis: Preise netto eingeben. Leere Positionen werden nicht gewertet. Gleicher Preis: erster Bieter gewinnt.").font = Font(italic=True, color="5B6560")
    for col, w in zip("ABCDEFGHIJK", (6, 42, 8, 9, 12, 14, 12, 14, 12, 14, 18)):
        ws.column_dimensions[col].width = w
    ws.freeze_panes = "C8"
    ws.page_setup.orientation = "landscape"; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.print_title_rows = "6:7"
    # Beispiel
    bsp = [("Baustelleneinrichtung", "psch", 1, 2400, 2150, 2600), ("Aushub Baugrube", "m³", 180, 14.5, 16, 13.9),
           ("Bodenplatte C25/30, 25 cm", "m³", 32, 245, 238, 251), ("Mauerwerk 25 cm", "m²", 210, 78, 82, 75.5)]
    for i, (t, e, m, a, b, c) in enumerate(bsp):
        r = first + i
        ws.cell(r, 2, t); ws.cell(r, 3, e); ws.cell(r, 4, m); ws.cell(r, 5, a); ws.cell(r, 7, b); ws.cell(r, 9, c)
    ws["E6"], ws["G6"], ws["I6"] = "Bau Muster GmbH", "Huber Bau", "Maier & Söhne"
    wb.save(f"{OUT}/Preisspiegel_Angebotsvergleich.xlsx")


FEIERTAGE = {  # Österreich, bundesweit
    2026: ["01-01", "01-06", "04-06", "05-01", "05-14", "05-25", "06-04", "08-15", "10-26", "11-01", "12-08", "12-25", "12-26"],
    2027: ["01-01", "01-06", "03-29", "05-01", "05-06", "05-17", "05-27", "08-15", "10-26", "11-01", "12-08", "12-25", "12-26"],
    2028: ["01-01", "01-06", "04-17", "05-01", "05-25", "06-05", "06-15", "08-15", "10-26", "11-01", "12-08", "12-25", "12-26"],
}


def bauzeitenplan():
    wb = Workbook(); ws = wb.active; ws.title = "Bauzeitenplan"
    ft = wb.create_sheet("Feiertage")
    ft["A1"] = "Feiertage Österreich (bundesweit) – bei Bedarf ergänzen"; ft["A1"].font = Font(bold=True)
    r = 2
    for jahr, tage in FEIERTAGE.items():
        for t in tage:
            ft.cell(r, 1, dt.date(jahr, int(t[:2]), int(t[3:]))).number_format = "DD.MM.YYYY"; r += 1
    ft.column_dimensions["A"].width = 14
    nft = r - 1
    WOCHEN = 52; W0 = 9  # erste Wochenspalte = I
    kopf(ws, "Bauzeitenplan", 8)
    ws["A5"] = "Projektstart (Montag):"; ws["A5"].font = Font(bold=True)
    ws.merge_cells("A5:B5"); ws["C5"] = dt.date(2027, 3, 1); ws["C5"].fill = GELB; ws["C5"].number_format = "DD.MM.YYYY"
    ws["E5"] = "Arbeitstage ohne Wochenenden und Feiertage (Blatt „Feiertage“)."; ws["E5"].font = Font(italic=True, color="5B6560")
    heads = ["Nr.", "Vorgang / Gewerk", "Firma", "Start", "Dauer (AT)", "Ende", "Status", "Fertig %"]
    for c, h in enumerate(heads, 1):
        x = ws.cell(7, c, h); x.fill = GRUEN; x.font = WEISS; x.border = RAHMEN; x.alignment = Alignment(horizontal="center", wrap_text=True)
    for w in range(WOCHEN):
        col = W0 + w
        ws.cell(6, col, f'="KW"&_xlfn.ISOWEEKNUM($C$5+{7 * w})').font = Font(size=8, bold=True)
        x = ws.cell(7, col, f"=$C$5+{7 * w}"); x.number_format = "DD.MM"; x.font = Font(size=8, color="FFFFFF"); x.fill = GRUEN
        x.alignment = Alignment(text_rotation=90, horizontal="center")
        ws.column_dimensions[L(col)].width = 3.2
    first, last = 8, 47
    dv = DataValidation(type="list", formula1='"offen,läuft,fertig,verzögert"', allow_blank=True); ws.add_data_validation(dv)
    for r in range(first, last + 1):
        ws.cell(r, 1, r - first + 1)
        ws.cell(r, 4).number_format = "DD.MM.YYYY"
        ws.cell(r, 6, f'=IF(OR(D{r}="",E{r}=""),"",WORKDAY(D{r},E{r}-1,Feiertage!$A$2:$A${nft}))').number_format = "DD.MM.YYYY"
        ws.cell(r, 8).number_format = "0%"
        dv.add(ws.cell(r, 7))
        for c in range(1, W0 + WOCHEN):
            ws.cell(r, c).border = RAHMEN
    rng = f"{L(W0)}{first}:{L(W0 + WOCHEN - 1)}{last}"
    tl = f"{L(W0)}$7"  # Wochenstart (relativ in Spalte)
    ws.conditional_formatting.add(rng, FormulaRule(formula=[f'AND($F{first}<>"",{tl}<=$F{first},{tl}+6>=$D{first},$G{first}="fertig")'], fill=PatternFill("solid", fgColor="9BBBA8"), stopIfTrue=True))
    ws.conditional_formatting.add(rng, FormulaRule(formula=[f'AND($F{first}<>"",{tl}<=$F{first},{tl}+6>=$D{first},$G{first}="verzögert")'], fill=PatternFill("solid", fgColor="E8A090"), stopIfTrue=True))
    ws.conditional_formatting.add(rng, FormulaRule(formula=[f'AND($F{first}<>"",{tl}<=$F{first},{tl}+6>=$D{first})'], fill=PatternFill("solid", fgColor="1F5F3F"), stopIfTrue=True))
    ws.conditional_formatting.add(rng, FormulaRule(formula=[f'AND(TODAY()>={tl},TODAY()<={tl}+6)'], fill=PatternFill("solid", fgColor="FFF4CC")))
    vorgaenge = [("Baustelleneinrichtung", 3), ("Erdarbeiten, Aushub", 5), ("Fundamente, Bodenplatte", 8), ("Rohbau Mauerwerk, Decken", 25),
                 ("Dachstuhl", 5), ("Dachdeckung, Spengler", 8), ("Fenster, Außentüren", 4), ("Elektro Rohinstallation", 8),
                 ("Heizung, Sanitär, Lüftung Rohinstallation", 10), ("Innenputz", 10), ("Estrich (inkl. Trocknung)", 25),
                 ("Fassade, Wärmedämmung", 15), ("Fliesen", 10), ("Maler", 8), ("Bodenbeläge", 6), ("Endmontage Elektro, HKLS", 6),
                 ("Außenanlagen", 10), ("Abnahme, Übergabe", 1)]
    for i, (t, d) in enumerate(vorgaenge):
        r = first + i
        ws.cell(r, 2, t); ws.cell(r, 5, d)
        ws.cell(r, 4, "=C5" if i == 0 else f"=WORKDAY(F{r - 1},1,Feiertage!$A$2:$A${nft})")
    ws.cell(last + 2, 2, "Tipp: Start einer Zeile überschreiben, wenn Gewerke parallel laufen. Die Formel verkettet sonst nacheinander.").font = Font(italic=True, color="5B6560")
    for col, w in zip("ABCDEFGH", (5, 36, 16, 11, 8, 11, 10, 8)):
        ws.column_dimensions[col].width = w
    ws.freeze_panes = ws.cell(first, W0)
    ws.page_setup.orientation = "landscape"; ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0
    wb.save(f"{OUT}/Bauzeitenplan_Gantt.xlsx")


def tabelle_kopf(ws, zeile, heads):
    for c, h in enumerate(heads, 1):
        x = ws.cell(zeile, c, h); x.fill = GRUEN; x.font = WEISS; x.border = RAHMEN
        x.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)


def aufmass():
    wb = Workbook(); ws = wb.active; ws.title = "Aufmaß"
    kopf(ws, "Aufmaßblatt / Mengenermittlung", 10)
    heads = ["Pos.-Nr.", "Bezeichnung / Ort", "Einheit", "Anzahl", "Länge m", "Breite m", "Höhe m", "Art", "Menge", "Bemerkung"]
    tabelle_kopf(ws, 6, heads)
    first, last = 7, 106
    dv_e = DataValidation(type="list", formula1='"m,m²,m³,Stk,kg,t,lfm,psch"', allow_blank=True)
    dv_a = DataValidation(type="list", formula1='"Zurechnung,Abzug"', allow_blank=True)
    ws.add_data_validation(dv_e); ws.add_data_validation(dv_a)
    for r in range(first, last + 1):
        dv_e.add(ws.cell(r, 3)); dv_a.add(ws.cell(r, 8))
        ws.cell(r, 9, f'=IF(COUNT(D{r}:G{r})=0,"",IF(D{r}="",1,D{r})*IF(E{r}="",1,E{r})*IF(F{r}="",1,F{r})*IF(G{r}="",1,G{r})*IF(H{r}="Abzug",-1,1))')
        ws.cell(r, 9).number_format = "#,##0.000"
        for c in range(1, 11):
            ws.cell(r, c).border = RAHMEN
            if c in (1, 2, 3, 4, 5, 6, 7, 8, 10) and r % 2: ws.cell(r, c).fill = HELL
    ws.conditional_formatting.add(f"A{first}:J{last}", FormulaRule(formula=[f'$H{first}="Abzug"'], font=Font(color="A8321E")))
    bsp = [(1, "Wand Achse A, EG", "m²", 1, 9.5, None, 2.75, "Zurechnung"), (1, "Fenster F1", "m²", 3, 1.2, None, 1.4, "Abzug"),
           (2, "Bodenplatte", "m³", 1, 11.0, 9.5, 0.25, "Zurechnung")]
    for i, row in enumerate(bsp):
        for c, v in enumerate(row, 1):
            if v is not None: ws.cell(first + i, c, v)
    for col, w in zip("ABCDEFGHIJ", (8, 34, 8, 8, 9, 9, 9, 12, 12, 24)):
        ws.column_dimensions[col].width = w
    ws.freeze_panes = "A7"; ws.print_title_rows = "6:6"
    ws.page_setup.orientation = "landscape"; ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0
    su = wb.create_sheet("Summen je Position")
    su["A1"] = "Summen je Position (automatisch aus dem Aufmaß)"; su["A1"].font = Font(size=14, bold=True, color="1F5F3F")
    tabelle_kopf(su, 3, ["Pos.-Nr.", "Bezeichnung (erste Zeile)", "Einheit", "Menge gesamt"])
    for i in range(1, 51):
        r = 3 + i
        su.cell(r, 1, i)
        su.cell(r, 2, f'=IF(COUNTIF(Aufmaß!$A${first}:$A${last},A{r})=0,"",INDEX(Aufmaß!$B${first}:$B${last},MATCH(A{r},Aufmaß!$A${first}:$A${last},0)))')
        su.cell(r, 3, f'=IF(B{r}="","",INDEX(Aufmaß!$C${first}:$C${last},MATCH(A{r},Aufmaß!$A${first}:$A${last},0)))')
        su.cell(r, 4, f'=IF(B{r}="","",SUMIF(Aufmaß!$A${first}:$A${last},A{r},Aufmaß!$I${first}:$I${last}))')
        su.cell(r, 4).number_format = "#,##0.000"
        for c in range(1, 5): su.cell(r, c).border = RAHMEN
    for col, w in zip("ABCD", (9, 40, 9, 15)): su.column_dimensions[col].width = w
    wb.save(f"{OUT}/Aufmassblatt.xlsx")


BEGEHUNG = [
    ("Unterlagen", ["SiGe-Plan auf der Baustelle verfügbar und aktuell", "Vorankündigung sichtbar ausgehängt", "Baustellenordnung bekannt, Unterweisungen dokumentiert", "Erste-Hilfe-Kasten, Ersthelfer, Notrufnummern ausgehängt"]),
    ("Absturz", ["Absturzsicherungen an Decken- und Dachrändern", "Öffnungen in Decken tragfähig abgedeckt", "Gerüste freigegeben und gekennzeichnet", "Leitern standsicher, nur für kurze Arbeiten"]),
    ("Erdarbeiten", ["Baugruben und Gräben gesichert, Böschungswinkel eingehalten", "Absturzsicherung an Baugrubenrändern", "Leitungen erhoben und gekennzeichnet"]),
    ("Elektro und Maschinen", ["Baustromverteiler mit FI, Leitungen unbeschädigt", "Kran und Hebezeuge geprüft, Anschlagmittel in Ordnung", "Maschinen mit Schutzeinrichtungen"]),
    ("Ordnung und Wege", ["Verkehrswege frei und tragfähig", "Lagerflächen geordnet, Material standsicher", "Beleuchtung ausreichend", "Abfälle getrennt und entsorgt"]),
    ("Persönliche Schutzausrüstung", ["Helm, Sicherheitsschuhe, Warnkleidung getragen", "Gehör-, Augen-, Atemschutz bei Bedarf", "PSA gegen Absturz vorhanden und geprüft"]),
    ("Gefahrstoffe und Brandschutz", ["Gefahrstoffe gekennzeichnet, Sicherheitsdatenblätter vorhanden", "Feuerlöscher vorhanden, Heißarbeiten freigegeben"]),
    ("Sanitär", ["Toiletten, Waschgelegenheit und Aufenthaltsraum vorhanden"]),
]


def begehung():
    wb = Workbook(); ws = wb.active; ws.title = "Begehung"
    kopf(ws, "Baustellenbegehung – Sicherheit und Gesundheitsschutz", 6)
    ws["A5"] = "Teilnehmer:"; ws["A5"].font = Font(bold=True)
    ws.merge_cells("B5:F5"); ws["B5"].fill = GELB
    tabelle_kopf(ws, 7, ["Nr.", "Prüfpunkt", "Ergebnis", "Mangel / Bemerkung", "Zuständig (Firma)", "Frist"])
    dv = DataValidation(type="list", formula1='"in Ordnung,Mangel,entfällt"', allow_blank=True); ws.add_data_validation(dv)
    r = 8; n = 1
    for gruppe, punkte in BEGEHUNG:
        ws.cell(r, 1, gruppe).font = Font(bold=True, color="1F5F3F")
        ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=6); ws.cell(r, 1).fill = HELL; r += 1
        for p in punkte:
            ws.cell(r, 1, n); ws.cell(r, 2, p); dv.add(ws.cell(r, 3)); ws.cell(r, 6).number_format = "DD.MM.YYYY"
            for c in range(1, 7):
                ws.cell(r, c).border = RAHMEN; ws.cell(r, c).alignment = Alignment(wrap_text=True, vertical="top")
            r += 1; n += 1
    last = r - 1
    ws.conditional_formatting.add(f"A8:F{last}", FormulaRule(formula=['$C8="Mangel"'], fill=PatternFill("solid", fgColor="F8D7CF")))
    ws.conditional_formatting.add(f"A8:F{last}", FormulaRule(formula=['$C8="in Ordnung"'], fill=BEST))
    r += 1
    for lab, f in (("Mängel offen:", f'=COUNTIF(C8:C{last},"Mangel")'), ("In Ordnung:", f'=COUNTIF(C8:C{last},"in Ordnung")'),
                   ("Noch nicht geprüft:", f'={n - 1}-COUNTA(C8:C{last})')):
        ws.cell(r, 2, lab).font = Font(bold=True); ws.cell(r, 3, f).font = Font(bold=True); r += 1
    r += 1
    ws.cell(r, 1, "Nächste Begehung am:").font = Font(bold=True); ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=2)
    ws.cell(r, 3).fill = GELB; ws.cell(r, 3).number_format = "DD.MM.YYYY"; r += 3
    ws.cell(r, 2, "_______________________________\nBaustellenkoordinator").alignment = Alignment(wrap_text=True)
    ws.cell(r, 4, "_______________________________\nBauleitung / Polier").alignment = Alignment(wrap_text=True)
    ws.row_dimensions[r].height = 34
    for col, w in zip("ABCDEF", (6, 46, 13, 34, 20, 12)): ws.column_dimensions[col].width = w
    ws.print_title_rows = "7:7"; ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0
    wb.save(f"{OUT}/Baustellenbegehung_SiGe.xlsx")


GEWERKE = ["Baumeister, Rohbau", "Erdarbeiten", "Zimmerer", "Dachdecker, Spengler", "Fenster, Türen", "Elektro", "Heizung, Lüftung, Sanitär",
           "Innenputz", "Estrich", "Fassade, Dämmung", "Fliesen", "Maler", "Bodenleger", "Tischler", "Außenanlagen", "Planung, Behörde, Nebenkosten"]


def kosten():
    wb = Workbook(); ws = wb.active; ws.title = "Kostenübersicht"
    re = wb.create_sheet("Rechnungen")
    kopf(ws, "Kostenverfolgung Bauvorhaben", 9)
    tabelle_kopf(ws, 6, ["Gewerk", "Budget (Schätzung)", "Auftrag netto", "Nachträge", "Prognose", "Bezahlt bisher", "Noch offen", "Abweichung zum Budget", "Abw. %"])
    first = 7; last = first + len(GEWERKE) - 1
    for i, g in enumerate(GEWERKE):
        r = first + i
        ws.cell(r, 1, g)
        ws.cell(r, 5, f'=IF(C{r}="",B{r},C{r}+D{r})')
        ws.cell(r, 6, f'=SUMIF(Rechnungen!$B$5:$B$304,A{r},Rechnungen!$F$5:$F$304)')
        ws.cell(r, 7, f"=E{r}-F{r}")
        ws.cell(r, 8, f'=IF(B{r}="","",E{r}-B{r})')
        ws.cell(r, 9, f'=IF(OR(B{r}="",B{r}=0),"",H{r}/B{r})')
        for c in range(1, 10):
            ws.cell(r, c).border = RAHMEN
            ws.cell(r, c).number_format = "0.0%" if c == 9 else EUR
            if c in (2, 3, 4): ws.cell(r, c).fill = HELL
    t = last + 1
    ws.cell(t, 1, "Summe").font = Font(bold=True)
    for c in range(2, 9):
        col = L(c); ws.cell(t, c, f"=SUM({col}{first}:{col}{last})").font = Font(bold=True)
        ws.cell(t, c).number_format = EUR; ws.cell(t, c).border = RAHMEN
    ws.cell(t, 9, f'=IF(B{t}=0,"",H{t}/B{t})').number_format = "0.0%"
    ws.conditional_formatting.add(f"H{first}:I{t}", FormulaRule(formula=[f'AND(ISNUMBER($H{first}),$H{first}>0)'], fill=PatternFill("solid", fgColor="F8D7CF")))
    ws.conditional_formatting.add(f"H{first}:I{t}", FormulaRule(formula=[f'AND(ISNUMBER($H{first}),$H{first}<0)'], fill=BEST))
    ws.cell(t + 2, 1, "Prognose = Auftrag + Nachträge; ohne Auftrag zählt das Budget. Bezahlt kommt aus dem Blatt „Rechnungen“. Alle Beträge netto.").font = Font(italic=True, color="5B6560")
    for col, w in zip("ABCDEFGHI", (30, 15, 15, 13, 15, 15, 15, 16, 9)): ws.column_dimensions[col].width = w
    ws.freeze_panes = "B7"; ws.page_setup.orientation = "landscape"; ws.sheet_properties.pageSetUpPr.fitToPage = True
    re["A1"] = "Rechnungsjournal"; re["A1"].font = Font(size=14, bold=True, color="1F5F3F")
    re["A2"] = "Gewerk aus der Liste wählen – dann zählt die Zahlung automatisch in der Kostenübersicht."; re["A2"].font = Font(italic=True, color="5B6560")
    tabelle_kopf(re, 4, ["Datum", "Gewerk", "Firma", "Rechnungs-Nr.", "Betrag netto", "Bezahlt netto", "Bezahlt am", "Bemerkung"])
    dv = DataValidation(type="list", formula1=f"=Kostenübersicht!$A${first}:$A${last}", allow_blank=True); re.add_data_validation(dv)
    for r in range(5, 305):
        dv.add(re.cell(r, 2)); re.cell(r, 1).number_format = re.cell(r, 7).number_format = "DD.MM.YYYY"
        re.cell(r, 5).number_format = re.cell(r, 6).number_format = EUR
        for c in range(1, 9): re.cell(r, c).border = RAHMEN
    for col, w in zip("ABCDEFGH", (11, 28, 22, 14, 14, 14, 11, 24)): re.column_dimensions[col].width = w
    re.freeze_panes = "A5"
    # Beispiel
    for g, b, a in (("Baumeister, Rohbau", 180000, 186500), ("Elektro", 28000, 26900), ("Fenster, Türen", 32000, None)):
        r = first + GEWERKE.index(g); ws.cell(r, 2, b)
        if a: ws.cell(r, 3, a)
    ws.cell(first, 4, 4200)
    re["A5"] = dt.date(2027, 4, 15); re["B5"] = "Baumeister, Rohbau"; re["C5"] = "Bau Muster GmbH"; re["D5"] = "AR-1"; re["E5"] = 60000; re["F5"] = 58200
    wb.save(f"{OUT}/Kostenverfolgung.xlsx")


if __name__ == "__main__":
    preisspiegel(); bauzeitenplan(); aufmass(); begehung(); kosten(); print("ok")
