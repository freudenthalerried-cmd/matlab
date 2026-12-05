"""Erzeugt Etsy-Produktbilder (2400x1800, 4:3) aus den Excel-Vorlagen.
Ablauf: xlsx -> PDF (LibreOffice) -> PNG (pdftoppm) -> Bild mit Titel und Vorteilen (Pillow).
Aufruf: python3 build_bilder.py   (schreibt nach ./bilder/)
"""
import os, subprocess, tempfile, glob
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HIER = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HIER, "bilder"); os.makedirs(OUT, exist_ok=True)
F = "/usr/share/fonts/truetype/dejavu/DejaVuSans"
GRUEN, MINT, WEISS = (28, 46, 42), (120, 220, 180), (255, 255, 255)
W, H = 2400, 1800

PRODUKTE = {
    "Bautagebuch": ("Bautagebuch", ["Wetter per Dropdown", "Stunden automatisch", "Auswertung Schlechtwettertage"], "9,90 €"),
    "Regiebericht": ("Regiebericht", ["Lohn, Material, Geräte", "Netto, USt., Brutto automatisch", "A4 mit Unterschriftsfeldern"], "7,90 €"),
    "Maengelliste_Abnahmeprotokoll": ("Mängelliste & Abnahme", ["Status und Priorität", "Überfällige Mängel rot", "Erledigungsquote"], "9,90 €"),
    "Preisspiegel_Angebotsvergleich": ("Preisspiegel", ["3 Bieter, 50 Positionen", "Günstigster automatisch grün", "Nachlass, USt., Rang"], "9,90 €"),
    "Bauzeitenplan_Gantt": ("Bauzeitenplan (Gantt)", ["52 Kalenderwochen", "Arbeitstage ohne Feiertage AT", "Status-Farben, Heute-Markierung"], "9,90 €"),
    "Aufmassblatt": ("Aufmaßblatt", ["Länge × Breite × Höhe × Anzahl", "Abzüge automatisch negativ", "Summen je Position"], "7,90 €"),
    "Baustellenbegehung_SiGe": ("Baustellenbegehung SiGe", ["24 Prüfpunkte nach Themen", "Mängel rot, Zuständig, Frist", "Zähler offene Mängel"], "7,90 €"),
    "Kostenverfolgung": ("Kostenverfolgung Bau", ["Budget, Auftrag, Nachträge", "Prognose und Abweichung in %", "Rechnungsjournal je Gewerk"], "9,90 €"),
}


def screenshot(xlsx, tmp):
    subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", tmp, xlsx],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    pdf = os.path.join(tmp, os.path.splitext(os.path.basename(xlsx))[0] + ".pdf")
    base = os.path.join(tmp, "seite")
    subprocess.run(["pdftoppm", "-png", "-r", "130", "-f", "1", "-l", "1", pdf, base], check=True)
    png = sorted(glob.glob(base + "*.png"))[0]
    img = Image.open(png).convert("RGB")
    # weißen Rand abschneiden
    bg = Image.new("RGB", img.size, WEISS)
    from PIL import ImageChops
    box = ImageChops.difference(img, bg).getbbox()
    return img.crop(box) if box else img


def bild(name, titel, punkte, preis, shot):
    im = Image.new("RGB", (W, H), GRUEN); d = ImageDraw.Draw(im)
    d.text((120, 110), "EXCEL-VORLAGE · BAU", font=ImageFont.truetype(F + "-Bold.ttf", 46), fill=MINT)
    d.text((120, 180), titel, font=ImageFont.truetype(F + "-Bold.ttf", 120), fill=WEISS)
    fy = 380
    for p in punkte:
        d.text((120, fy), "✓  " + p, font=ImageFont.truetype(F + ".ttf", 56), fill=WEISS); fy += 85
    d.rounded_rectangle((120, H - 230, 560, H - 110), radius=24, fill=MINT)
    d.text((340, H - 170), preis, font=ImageFont.truetype(F + "-Bold.ttf", 64), fill=GRUEN, anchor="mm")
    d.text((620, H - 170), "Excel · LibreOffice · Google Sheets · Sofort-Download", font=ImageFont.truetype(F + ".ttf", 40), fill=(200, 215, 210), anchor="lm")
    # Screenshot rechts, leicht vergrößert, mit Schatten
    maxw, maxh = 1500, 1100
    s = shot.copy(); s.thumbnail((maxw, maxh), Image.LANCZOS)
    x, y = W - s.width - 110, max(660, (H - s.height) // 2 + 40) if s.width > s.height * 1.3 else (H - s.height) // 2 + 40
    sh = Image.new("RGBA", (s.width + 60, s.height + 60), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rectangle((30, 30, s.width + 30, s.height + 30), fill=(0, 0, 0, 140))
    sh = sh.filter(ImageFilter.GaussianBlur(18))
    im.paste(sh, (x - 18, y - 12), sh)
    frame = Image.new("RGB", (s.width + 16, s.height + 16), WEISS); frame.paste(s, (8, 8))
    im.paste(frame, (x - 8, y - 8))
    im.save(os.path.join(OUT, name + ".jpg"), quality=90)


def bundle(shots):
    im = Image.new("RGB", (W, H), GRUEN); d = ImageDraw.Draw(im)
    d.text((W // 2, 150), "Bau-Vorlagen Paket", font=ImageFont.truetype(F + "-Bold.ttf", 120), fill=WEISS, anchor="mm")
    d.text((W // 2, 270), "8 Excel-Vorlagen für Bauleiter, Poliere und Bauherren", font=ImageFont.truetype(F + ".ttf", 56), fill=MINT, anchor="mm")
    n = len(shots)
    for i, s in enumerate(shots):
        t = s.copy(); t.thumbnail((520, 640), Image.LANCZOS)
        cx = 340 + i * (W - 680) // (n - 1); cy = 900 + (40 if i % 2 else -40)
        fr = Image.new("RGB", (t.width + 12, t.height + 12), WEISS); fr.paste(t, (6, 6))
        fr = fr.rotate((-6, 4, -2, 5, -4)[i % 5], expand=True, fillcolor=GRUEN)
        im.paste(fr, (cx - fr.width // 2, cy - fr.height // 2))
    d.rounded_rectangle((W // 2 - 430, H - 240, W // 2 + 430, H - 110), radius=24, fill=MINT)
    d.text((W // 2, H - 175), "39,90 € statt 73,20 €", font=ImageFont.truetype(F + "-Bold.ttf", 56), fill=GRUEN, anchor="mm")
    im.save(os.path.join(OUT, "Bundle.jpg"), quality=90)


if __name__ == "__main__":
    shots = []
    for name, (titel, punkte, preis) in PRODUKTE.items():
        with tempfile.TemporaryDirectory() as tmp:
            s = screenshot(os.path.join(HIER, name + ".xlsx"), tmp)
        shots.append(s); bild(name, titel, punkte, preis, s)
    bundle(shots)
    print("ok", sorted(os.listdir(OUT)))
