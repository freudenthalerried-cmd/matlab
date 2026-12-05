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


if __name__ == "__main__":
    preisspiegel(); bauzeitenplan(); print("ok")
