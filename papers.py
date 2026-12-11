"""Build the two-page overview and typeset the two mathematical drafts."""

import subprocess
from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory

import os
from pypdf import PdfReader, PdfWriter
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

ROOT = Path(__file__).resolve().parent
URL = "https://github.com/grp06/erdos-470"
FONTS = Path(os.environ.get("PDF_FONTS", "/usr/share/fonts/truetype/dejavu"))
for face in ("DejaVuSans", "DejaVuSans-Bold"):
    pdfmetrics.registerFont(TTFont(face, str(FONTS / f"{face}.ttf")))

INK = HexColor("#142B2C")
GREEN = HexColor("#096056")
GREY = HexColor("#425D5C")
PALE = HexColor("#E9F4F1")
RUST = HexColor("#B63F20")
LINE = HexColor("#ABC6C1")


def label(c, x, y, s, size=10, color=INK, face="DejaVuSans", right=False):
    c.setFillColor(color)
    c.setFont(face, size)
    length = pdfmetrics.stringWidth(s, face, size)
    assert (x - length >= 34) if right else (x + length <= 563), s
    (c.drawRightString if right else c.drawString)(x, y, s)


def rule(c, y, left=54, right=558):
    c.setStrokeColor(LINE)
    c.setLineWidth(0.65)
    c.line(left, y, right, y)


def link(c, x, y, text, url, size=9):
    label(c, x, y, text, size, GREEN, "DejaVuSans-Bold")
    end = x + pdfmetrics.stringWidth(text, "DejaVuSans-Bold", size)
    c.linkURL(url, (x, y-4, end, y+size+2), relative=0, thickness=0)
    rule(c, y-2, x, end)


def paper(folder, stem, section, title):
    path = ROOT / folder
    with TemporaryDirectory() as tmp:
        subprocess.run(["tectonic", "--outdir", tmp, str(path / (stem + ".tex"))], check=True)
        book = PdfReader(Path(tmp) / (stem + ".pdf"))
        out = PdfWriter(clone_from=book)
        out.add_metadata({"/Author": "George Pickett", "/Subject": "AI-assisted research draft for review"})
        for i, p in enumerate(out.pages, 1):
            stream = BytesIO()
            c = canvas.Canvas(stream, pagesize=(612, 792), invariant=True)
            label(c, 74, 749, "ERDŐS 470  /  " + section, 8.5, GREEN, "DejaVuSans-Bold")
            label(c, 538, 749, "George Pickett    /    11 December 2026", 8.5, GREY, right=True)
            rule(c, 740, 74, 538)
            label(c, 74, 44, "AI-assisted draft for review    /    " + title, 8.2, GREY)
            label(c, 538, 44, f"{i}  /  {len(book.pages)}", 8.5, GREY, right=True)
            c.save()
            stream.seek(0)
            p.merge_page(PdfReader(stream).pages[0])
        out.write(path / (stem + ".pdf"))


def overview():
    c = canvas.Canvas(str(ROOT / "overview.pdf"), pagesize=(612, 792), invariant=True)
    c.setAuthor("George Pickett")
    c.setTitle("Weird numbers and Erdős problem 470")
    c.setSubject("A proposed proof of part (ii) and a finite result for part (i)")

    def frame(i):
        label(c, 54, 751, "NUMBER THEORY     /     ERDŐS 470", 9, GREEN, "DejaVuSans-Bold")
        label(c, 558, 751, "George Pickett    /    11 December 2026", 9, GREY, right=True)
        rule(c, 739)
        rule(c, 56)
        link(c, 54, 36, "github.com/grp06/erdos-470", URL, 8.5)
        label(c, 558, 36, f"AI-assisted draft for review     /     {i} of 2", 8.5, GREY, right=True)

    def heading(y, text):
        label(c, 54, y, text, 14, GREEN, "DejaVuSans-Bold")

    def body(y, *lines):
        for j, line in enumerate(lines):
            label(c, 54, y-16*j, line, 10.6)

    frame(1)
    label(c, 54, 692, "Why 70 is weird", 32, INK, "DejaVuSans-Bold")
    body(659, "Add up the positive divisors of 70, leaving out 70 itself.")
    c.setFillColor(PALE)
    c.roundRect(54, 584, 504, 54, 6, fill=1, stroke=0)
    label(c, 76, 603, "1  +  2  +  5  +  7  +  10  +  14  +  35  =  74", 17, GREEN, "DejaVuSans-Bold")
    body(556, "To get exactly 70, you’d have to leave out 4. Only 1 and 2 are small enough,",
         "and together they make just 3. Having too much in total, with no way to",
         "select an exact sum, is what makes a number weird.")
    body(489, "70 has another property. None of its smaller divisors is weird. That makes",
         "70 a primitive weird number. Are there infinitely many of these?")
    heading(423, "A proposed answer to part (ii)")
    body(399, "The draft argues yes. Start with a power of two, then multiply by two distinct",
         "odd primes. The claim is that every sufficiently large power of two works,",
         "and the number of prime pairs that work grows without bound.")
    body(340, "Giuseppe Melfi proved infinitude assuming a bound on gaps between primes.",
         "The new argument lets two short intervals move together. It only needs both",
         "to contain primes at enough positions. Page 2 shows why that helps.")
    body(278, "The two primes can even have a ratio close to any positive integer.",
         "For example, two verified pairs give 469.99999650 and 470.00000350.")
    heading(231, "What about an odd weird number?")
    body(207, "Part (i) stays open. A computer-assisted argument rules out odd examples",
         "through 10³². A separate argument says that if an odd example exists, its",
         "proper divisors add up to less than 105% of the number itself.")
    body(144, "I directed the search using AI. The models developed the arguments, wrote",
         "code and checked each other’s work. The prime estimate still needs outside",
         "review. No finite computation can establish the infinitude claim.")
    link(c, 54, 78, "Original problem", "https://www.erdosproblems.com/470")
    link(c, 186, 78, "Melfi’s result", "https://doi.org/10.1016/j.jnt.2014.07.024")
    link(c, 302, 78, "Odd search", URL + "/tree/main/height32")
    link(c, 413, 78, "The 5% bound", URL + "/tree/main/index-bound")
    c.showPage()

    frame(2)
    label(c, 54, 695, "A gap you can check by hand", 26, INK, "DejaVuSans-Bold")
    body(660, "Take 64 × 241 × 257 = 3,963,968. Its proper divisors add up to 3,965,404.",
         "The extra amount, 1,436, is what we need to leave out.")
    body(602, "A multiple of both primes is already too big. The other divisors fall into",
         "three groups. Each uses the powers 1, 2, 4, 8, 16, 32, 64, which total 127.")
    for i, (s, t) in enumerate([("Powers of two alone", "at most 127"),
                                ("241 times powers of two", "241 × a whole number"),
                                ("257 times powers of two", "257 × a whole number")]):
        y = 541 - 23*i
        label(c, 66, y, s, 10.5, GREY)
        label(c, 542, y, t, 10.5, INK, "DejaVuSans-Bold", True)
    body(456, "With five or fewer copies of 241 and 257 in total, the most you can leave out is",
         "5 × 257 + 127 = 1,412. With six or more, the least is 6 × 241 = 1,446.")
    # Linear scale on [1400,1458]. The bars indicate bounding regions.
    def axis(x):
        return 58 + (x - 1400) * 8.55
    c.setLineWidth(2)
    c.setStrokeColor(LINE)
    c.line(axis(1400), 390, axis(1458), 390)
    c.setStrokeColor(GREEN)
    c.setLineWidth(6)
    c.line(axis(1400), 390, axis(1412), 390)
    c.line(axis(1446), 390, axis(1458), 390)
    c.setFillColor(RUST)
    c.circle(axis(1436), 390, 5, stroke=0, fill=1)
    for x, clr in ((1412, GREEN), (1436, RUST), (1446, GREEN)):
        label(c, axis(x)-19, 366, f"{x:,}", 11, clr, "DejaVuSans-Bold")
    label(c, axis(1436)-43, 406, "required sum", 10, RUST, "DejaVuSans-Bold")
    body(330, "The target falls in the gap. So this number is weird. The same test works",
         "for many pairs, but how do we know we won’t eventually run out of primes?")
    heading(264, "The step that needs checking")
    body(240, "Choose two intervals so any pair of primes in them creates a gap like this.",
         "Slide them together, keeping the gap. If each interval misses primes at only",
         "a small share of positions, many positions have primes in both intervals.")
    body(176, "The key estimate is on page 2 of the proof. Sections 3 to 10 argue for it.",
         "The most useful check is whether the averaging in sections 6 to 8 holds",
         "uniformly across the required scales. Lean checks the implication once",
         "the required prime pairs exist. It does not check that estimate.")
    link(c, 54, 83, "Full argument", URL + "/blob/main/primitive/primitive.pdf")
    link(c, 177, 83, "Prime ratios", URL + "/blob/main/prime-ratios/ratios.pdf")
    link(c, 294, 83, "Lean statement", URL + "/blob/main/primitive/Geometry.lean")
    link(c, 427, 83, "Earlier gap test", "https://arxiv.org/abs/1803.00324")
    c.showPage()
    c.save()


if __name__ == "__main__":
    overview()
    paper("primitive", "primitive", "PART II", "Infinitely many primitive weird numbers")
    paper("prime-ratios", "ratios", "COUNTING", "Prime ratios in weird numbers")
