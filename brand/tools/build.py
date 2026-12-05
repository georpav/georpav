import sys, os
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

FONT, OUT = sys.argv[1], sys.argv[2]
f = TTFont(FONT); gs = f.getGlyphSet(); cmap = f.getBestCmap(); upm = f['head'].unitsPerEm
hmtx = f['hmtx']

def text_path(s, x, y, size, length):
    sc = size / upm
    names = [cmap[ord(c)] for c in s]
    adv = [hmtx[n][0]*sc for n in names]
    extra = (length - sum(adv)) / (len(s) - 1)   # spacing adjust between glyphs
    d = []; cx = x
    for n, a in zip(names, adv):
        pen = SVGPathPen(gs)
        gs[n].draw(TransformPen(pen, (sc, 0, 0, -sc, cx, y)))
        d.append(pen.getCommands()); cx += a + extra
    return ' '.join(d)

def r(v): return v
MARK = ('<g stroke="{con}" stroke-width="1.6" stroke-dasharray="5 4">'
        '<line x1="30" y1="-14" x2="30" y2="114"/><line x1="70" y1="-14" x2="70" y2="114"/>'
        '<line x1="-14" y1="30" x2="114" y2="30"/><line x1="-14" y1="70" x2="114" y2="70"/></g>'
        '<g fill="{acc}"><path d="M40 0 H60 V60 H0 V40 H40 Z"/><path d="M80 0 H100 V100 H40 V80 H80 Z"/>'
        '<circle cx="10" cy="10" r="9"/><circle cx="10" cy="90" r="9"/></g>')
MARK_SOLID = ('<g fill="{acc}"><path d="M40 0 H60 V60 H0 V40 H40 Z"/><path d="M80 0 H100 V100 H40 V80 H80 Z"/>'
        '<circle cx="10" cy="10" r="9"/><circle cx="10" cy="90" r="9"/></g>')

P1 = text_path("madeprec", 150, 112, 92, 428)
P2 = text_path("se", 604, 112, 92, 98)
WORD = ('<line x1="150" y1="112" x2="730" y2="112" stroke="{con}" stroke-width="1.4" stroke-dasharray="6 5"/>'
        '<g fill="{ink}"><path d="'+P1+'"/><rect x="584" y="63" width="13" height="49"/><path d="'+P2+'"/></g>'
        '<circle cx="590.5" cy="36" r="14" fill="none" stroke="{acc}" stroke-width="1.5" stroke-dasharray="4 4"/>'
        '<circle cx="590.5" cy="36" r="7" fill="{acc}"/>')

T = {'light': dict(acc='#F28A12', ink='#1E2227', con='#B9C0CA', paper='#FFFFFF'),
     'dark':  dict(acc='#FF9F2E', ink='#F4F5F7', con='#3E4652', paper='#111418')}
HDR = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" role="img" aria-label="madeprecise"><title>madeprecise</title>'
def w(name, s): open(os.path.join(OUT, name), 'w').write(s + '\n')

for t, c in T.items():
    w(f'logo/madeprecise-lockup-{t}.svg', HDR.format(vb='0 0 740 140') + '<g transform="translate(20,20)">' + MARK.format(**c) + '</g>' + WORD.format(**c) + '</svg>')
    w(f'logo/madeprecise-wordmark-{t}.svg', HDR.format(vb='140 10 600 116') + WORD.format(**c) + '</svg>')
    w(f'logo/madeprecise-mark-{t}.svg', HDR.format(vb='-16 -16 132 132') + MARK.format(**c) + '</svg>')
    w(f'logo/madeprecise-mark-solid-{t}.svg', HDR.format(vb='-8 -8 116 116') + MARK_SOLID.format(**c) + '</svg>')
    border = '' if t == 'dark' else ' stroke="#DDE1E7" stroke-width="2"'
    w(f'icon/madeprecise-icon-{t}.svg', HDR.format(vb='0 0 160 160') + f'<rect x="1" y="1" width="158" height="158" rx="34" fill="{c["paper"]}"{border}/>' + '<g transform="translate(30,30)">' + MARK.format(**c) + '</g></svg>')
# favicon: dark tile, solid mark (no construction lines: they turn to noise at 16-32 px)
c = T['dark']
w('icon/favicon.svg', HDR.format(vb='0 0 160 160') + f'<rect width="160" height="160" rx="34" fill="{c["paper"]}"/><g transform="translate(26,26) scale(1.08)">' + MARK_SOLID.format(**c) + '</g></svg>')
