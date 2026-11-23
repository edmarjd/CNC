"""
Reprodução do template Beamer (tema UFPel) do arquivo dcvspvjzbqvt.pdf usando
reportlab, com as mesmas medidas, cores, fonte (PT Sans), logo, marca d'água
e elemento de canto do original.
"""
import os
import hashlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from reportlab.pdfgen import canvas
from reportlab.lib.colors import Color, white, black
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph, Table, TableStyle
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.utils import ImageReader

HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = os.path.join(HERE, "fonts")
EQ_CACHE = os.path.join(HERE, "_eq_cache")
os.makedirs(EQ_CACHE, exist_ok=True)

for name, fn in [("PTSans", "PT_Sans-Web-Regular.ttf"), ("PTSans-Bold", "PT_Sans-Web-Bold.ttf"),
                 ("PTSans-Italic", "PT_Sans-Web-Italic.ttf"),
                 ("PTSans-BoldItalic", "PT_Sans-Web-BoldItalic.ttf")]:
    pdfmetrics.registerFont(TTFont(name, os.path.join(FONT_DIR, fn)))
from reportlab.pdfbase.pdfmetrics import registerFontFamily
registerFontFamily("PTSans", normal="PTSans", bold="PTSans-Bold",
                   italic="PTSans-Italic", boldItalic="PTSans-BoldItalic")

# Medidas e cores do template (pt)
W, H = 453.54, 255.12
BLUE = Color(0.0, 0.2549, 0.54903)
ORANGE = Color(0.96078, 0.64706, 0.0)
RED = Color(1, 0, 0)
BLOCKS = {
    "remark": (Color(0.992, 0.929, 0.6), Color(0.998, 0.982, 0.9)),
    "alert": (Color(0.898, 0.624, 0.624), Color(0.975, 0.906, 0.906)),
    "example": (Color(0.898, 0.929, 0.6), Color(0.975, 0.982, 0.9)),
    "info": (Color(0.80, 0.86, 0.94), Color(0.95, 0.965, 0.985)),
}
TXT = 9.82
LM = 28.35        # margem esquerda do texto
RM = W - 24.66    # margem direita (blocos vão até 428.88)
TOP_Y = 40.0      # início da área de conteúdo (medido do topo)
BOT_Y = 236.0     # fim da área de conteúdo

WATERMARK = ImageReader(os.path.join(HERE, "watermark.png"))
CORNER = ImageReader(os.path.join(HERE, "corner.png"))
LOGO = ImageReader(os.path.join(HERE, "logo.png"))

# Fonte PT Sans também nas figuras do matplotlib
from matplotlib import font_manager
for fn in os.listdir(FONT_DIR):
    font_manager.fontManager.addfont(os.path.join(FONT_DIR, fn))
plt.rcParams.update({"font.family": "PT Sans", "mathtext.fontset": "custom",
                     "mathtext.rm": "PT Sans", "mathtext.it": "PT Sans:italic",
                     "mathtext.bf": "PT Sans:bold", "mathtext.sf": "PT Sans",
                     "axes.prop_cycle": matplotlib.cycler(color=["#00418C", "#F5A500", "#C0392B",
                                                                  "#2E8B57", "#6C3483"])})


def P(text, size=TXT, color=black, leading=None, align=0, font="PTSans"):
    ss = round(size * 0.72, 2)
    text = (text.replace("<sub>", f'<sub rise="{size*0.2:.2f}" size="{ss}">')
                .replace("<super>", f'<super rise="{size*0.36:.2f}" size="{ss}">'))
    st = ParagraphStyle("p", fontName=font, fontSize=size, leading=leading or size * 1.38,
                        textColor=color, alignment=align)
    return Paragraph(text, st)


def eq_image(latex, size=11.0, color="black"):
    """Renderiza uma equação LaTeX (mathtext) em PNG transparente. Retorna (path, w, h) em pt."""
    key = hashlib.md5(f"{latex}|{size}|{color}".encode()).hexdigest()
    path = os.path.join(EQ_CACHE, key + ".png")
    meta = path + ".txt"
    if not os.path.exists(path):
        fig = plt.figure(figsize=(0.01, 0.01))
        t = fig.text(0, 0, f"${latex}$", fontsize=size, color=color)
        fig.savefig(path, dpi=600, transparent=True, bbox_inches="tight", pad_inches=0.01)
        plt.close(fig)
        from PIL import Image
        im = Image.open(path).convert("RGBA")
        a = im.getchannel("A")
        solid = Image.new("RGBA", im.size, color)   # cor sólida + alfa (sem halo branco)
        solid.putalpha(a)
        solid.save(path)
        w, h = im.size
        open(meta, "w").write(f"{w*72/600} {h*72/600}")
    w, h = map(float, open(meta).read().split())
    return path, w, h


class Deck:
    def __init__(self, path, title, short_title, authors, short_authors, institute_lines, date,
                 subtitle=None):
        self.c = canvas.Canvas(path, pagesize=(W, H))
        self.c.setTitle(title.replace("\n", " "))
        self.c.setAuthor(short_authors)
        self.title, self.short_title = title, short_title
        self.authors, self.short_authors = authors, short_authors
        self.institute_lines, self.date, self.subtitle = institute_lines, date, subtitle
        self.pages = []           # lista de callables (precisamos do total antes de desenhar)
        self.sections = []

    # ---------- construção ----------
    def add(self, fn):
        self.pages.append(fn)

    def section(self, name):
        self.sections.append(name)
        idx = len(self.sections) - 1
        self.add(lambda d, i=idx: d._toc(current=i))

    def save(self):
        n = len(self.pages)
        for k, fn in enumerate(self.pages, 1):
            self._num, self._tot = k, n
            fn(self)
            self.c.showPage()
        self.c.save()

    # ---------- primitivas do tema ----------
    def y(self, top):
        return H - top

    def _bg(self, wm_top):
        c = self.c
        c.setFillColor(white)
        c.rect(0, 0, W, H, stroke=0, fill=1)
        c.drawImage(WATERMARK, 0, self.y(wm_top + 321.905), 170.079, 321.905)
        c.drawImage(CORNER, 419.521, self.y(240.485), 31.191, 42.52)

    def _rule(self, top, h):
        c = self.c
        c.setFillColor(BLUE); c.rect(0, self.y(top + h), 28.35, h, stroke=0, fill=1)
        c.setFillColor(ORANGE); c.rect(28.35, self.y(top + h), 4.25, h, stroke=0, fill=1)
        c.setFillColor(BLUE); c.rect(32.6, self.y(top + h), W - 32.6, h, stroke=0, fill=1)

    def frame(self, title):
        """Fundo + cabeçalho + rodapé de um frame comum."""
        c = self.c
        self._bg(0.0)
        self._rule(-0.42, 28.35)
        c.drawImage(LOGO, 2.125, self.y(25.801), 24.095, 24.095, mask="auto")
        c.setFillColor(white); c.setFont("PTSans", 12.91)
        c.drawString(42.52, self.y(7.71 + 10.2), title)
        self._rule(242.63, 1.42)
        c.setFillColor(BLUE); c.setFont("PTSans", 8.07)
        base = self.y(244.73 + 6.2)
        c.drawString(6.93, base, f"{self._num}/{self._tot}")
        c.drawString(32.6, base, self.short_authors)
        c.drawString(160.16, base, self.short_title)

    def title_page(self):
        c = self.c
        self._bg(-40.475)
        c.setFillColor(black)
        top = 27.03
        c.setFont("PTSans", 22.31)
        for line in self.title.split("\n"):
            c.drawString(28.35, self.y(top + 17.3), line)
            top += 23.5
        if self.subtitle:
            c.setFont("PTSans", 12.0); c.setFillColor(BLUE)
            c.drawString(28.35, self.y(top + 9.5), self.subtitle)
            top += 14
            c.setFillColor(black)
        p = P(self.authors, 9.82, leading=12.5)
        _, ph = p.wrap(W - 60, 100)
        a_top = top + 22
        p.drawOn(c, 28.35, self.y(a_top + ph))
        rule_top = max(123.31, a_top + ph + 20)
        self._rule(rule_top, 1.41)
        t = rule_top + 18.5
        c.setFillColor(black)
        for line in self.institute_lines:
            c.setFont("PTSans", 9.82); c.drawString(28.35, self.y(t + 7.6), line)
            t += 13.47
        c.drawString(28.35, self.y(226.2 + 7.6), self.date)

    def _toc(self, current=None):
        c = self.c
        self.frame("Sumário")
        n = len(self._all_sections)
        span = 160.0
        step = min(30.0, span / max(n, 1))
        start = 40 + (195 - step * (n - 1)) / 2 - 14
        for i, name in enumerate(self._all_sections):
            top = start + i * step
            shade = current is not None and i != current
            alpha = 0.18 if shade else 1.0
            c.saveState()
            c.setFillColor(Color(BLUE.red, BLUE.green, BLUE.blue, alpha))
            c.circle(28.08, self.y(top + 5.38), 5.38, stroke=0, fill=1)
            c.setFillColor(Color(1, 1, 1, 1.0 if not shade else 0.6)); c.setFont("PTSans", 8.97)
            c.drawCentredString(28.08, self.y(top + 8.4), str(i + 1))
            c.setFillColor(Color(0, 0, 0, alpha)); c.setFont("PTSans", 9.82)
            c.drawString(38.16, self.y(top + 8.6), name)
            c.restoreState()

    # ---------- conteúdo ----------
    def text(self, html, top, left=LM, width=None, size=TXT, color=black, align=0):
        width = width or (RM - left)
        p = P(html, size, color, align=align)
        _, h = p.wrap(width, 500)
        p.drawOn(self.c, left, self.y(top + h))
        return top + h

    def bullets(self, items, top, left=LM, width=None, size=TXT, gap=3.0):
        width = width or (RM - left)
        for it in items:
            sub = it.startswith("-")
            indent = 12.0 if sub else 0.0
            txt = it[1:].strip() if sub else it
            self.c.setFillColor(BLUE)
            r = 1.9 if not sub else 1.4
            self.c.circle(left + 3.6 + indent, self.y(top + 6.0), r, stroke=0, fill=1)
            top = self.text(txt, top, left + 12.4 + indent, width - 12.4 - indent, size) + gap
        return top

    def equation(self, latex, top, size=11.0, cx=None, left=None, max_w=None):
        path, w, h = eq_image(latex, size)
        if max_w and w > max_w:
            h, w = h * max_w / w, max_w
        x = left if left is not None else ((cx if cx is not None else (LM + RM) / 2) - w / 2)
        self.c.drawImage(path, x, self.y(top + h), w, h, mask="auto")
        return top + h

    def block(self, title, body_html, top, kind="remark", left=24.66, right=428.88,
              eqs=None, size=TXT):
        """Bloco colorido como no template. eqs: lista de latex desenhados após o texto."""
        tcol, bcol = BLOCKS[kind]
        c = self.c
        width = right - left
        inner = width - 2 * (LM - 24.66)
        th = 15.5
        parts = []
        h = 4.5
        if body_html:
            p = P(body_html, size)
            _, ph = p.wrap(inner, 500)
            parts.append(("p", p, ph)); h += ph
        for e in (eqs or []):
            path, w, eh = eq_image(e, 10.5)
            parts.append(("e", path, (w, eh))); h += eh + 3
        h += 4.5
        c.setFillColor(tcol); c.rect(left, self.y(top + th), width, th, stroke=0, fill=1)
        c.setFillColor(bcol); c.rect(left, self.y(top + th + h), width, h, stroke=0, fill=1)
        c.setFillColor(black); c.setFont("PTSans", 10.76)
        c.drawString(LM + left - 24.66, self.y(top + 11.4), title)
        t = top + th + 4.5
        for kind_, obj, extra in parts:
            if kind_ == "p":
                obj.drawOn(c, LM + left - 24.66, self.y(t + extra)); t += extra
            else:
                w, eh = extra
                c.drawImage(obj, left + (width - w) / 2, self.y(t + eh + 1.5), w, eh, mask="auto")
                t += eh + 3
        return top + th + h

    def image(self, path, top, left=None, width=None, height=None, cx=None):
        ir = ImageReader(path)
        iw, ih = ir.getSize()
        if width and not height:
            height = width * ih / iw
        elif height and not width:
            width = height * iw / ih
        if left is None:
            left = (cx if cx is not None else W / 2) - width / 2
        self.c.drawImage(ir, left, self.y(top + height), width, height, mask="auto")
        return top + height

    def table(self, data, top, col_widths, left=None, size=8.6, header=True, highlight_rows=(),
              first_col_left=False):
        rows = [[P(str(x), size, white if (header and i == 0) else black, leading=size * 1.25,
                   align=0 if (first_col_left and j == 0 and i > 0) else 1)
                 for j, x in enumerate(r)] for i, r in enumerate(data)]
        t = Table(rows, colWidths=col_widths)
        st = [("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
              ("TOPPADDING", (0, 0), (-1, -1), 1.6), ("BOTTOMPADDING", (0, 0), (-1, -1), 2.2),
              ("LINEBELOW", (0, -1), (-1, -1), 0.6, BLUE)]
        if header:
            st += [("BACKGROUND", (0, 0), (-1, 0), BLUE)]
        for i in range(1 if header else 0, len(data)):
            if i % 2 == 0:
                st.append(("BACKGROUND", (0, i), (-1, i), Color(0.94, 0.95, 0.975)))
        for r in highlight_rows:
            st.append(("BACKGROUND", (0, r), (-1, r), BLOCKS["remark"][1]))
        t.setStyle(TableStyle(st))
        tw, th = t.wrap(0, 0)
        if left is None:
            left = (W - tw) / 2
        t.drawOn(self.c, left, self.y(top + th))
        return top + th


def build(deck, sections):
    deck._all_sections = sections
    deck.save()
