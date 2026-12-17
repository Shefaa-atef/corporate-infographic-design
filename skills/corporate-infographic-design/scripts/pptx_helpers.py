"""Helpers for building editable infographic slides with python-pptx.

Every colour is a THEME colour (a:schemeClr), so changing the deck's colour set
in PowerPoint (Design > Variants > Colors) recolours the slide.

A colour spec is either a scheme name ('accent1') or a tuple
(name, lumMod, lumOff, alpha, satMod), all in percent, None to skip:
    ('accent1', 20, 80)        light tint of accent1
    ('dk2', 75)                darker dk2
    ('accent1', 50, 45, 45, 45)  muted, desaturated, 45% opaque (good for outlines)
"""
import os
from pptx.util import Inches, Pt
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR
from pptx.oxml.ns import qn
from lxml import etree


def clr(parent, c):
    if isinstance(c, str):
        c = (c,)
    e = etree.SubElement(parent, qn('a:schemeClr'), val=c[0])
    names = ('lumMod', 'lumOff', 'alpha', 'satMod')
    for name, v in zip(names, c[1:]):
        if v is not None and not (name == 'lumOff' and v == 0):
            etree.SubElement(e, qn('a:' + name), val=str(int(v * 1000)))
    return e


def _clear_fill(spPr):
    for tag in ('a:solidFill', 'a:noFill', 'a:gradFill'):
        for e in spPr.findall(qn(tag)):
            spPr.remove(e)


def _geom(spPr):
    g = spPr.find(qn('a:prstGeom'))
    return g if g is not None else spPr.find(qn('a:custGeom'))


def fill(sp, c):
    spPr = sp._element.spPr
    _clear_fill(spPr)
    f = etree.Element(qn('a:solidFill'))
    clr(f, c)
    _geom(spPr).addnext(f)


def gradn(sp, stops, ang=0):
    """Linear gradient through evenly spaced theme-colour stops. ang in degrees (0 = left to right, 90 = top to bottom)."""
    spPr = sp._element.spPr
    _clear_fill(spPr)
    g = etree.Element(qn('a:gradFill'), rotWithShape='1')
    gl = etree.SubElement(g, qn('a:gsLst'))
    n = len(stops)
    for i, c in enumerate(stops):
        clr(etree.SubElement(gl, qn('a:gs'), pos=str(int(i * 100000 / max(n - 1, 1)))), c)
    etree.SubElement(g, qn('a:lin'), ang=str(int(ang * 60000)), scaled='0')
    _geom(spPr).addnext(g)


def grad(sp, c1, c2, ang=0):
    gradn(sp, [c1, c2], ang)


def line(sp, c=None, w=0.75, dash=None):
    spPr = sp._element.spPr
    for e in spPr.findall(qn('a:ln')):
        spPr.remove(e)
    ln = etree.SubElement(spPr, qn('a:ln'), w=str(int(w * 12700)))
    if c is None:
        etree.SubElement(ln, qn('a:noFill'))
    else:
        clr(etree.SubElement(ln, qn('a:solidFill')), c)
        if dash:
            etree.SubElement(ln, qn('a:prstDash'), val=dash)
    eff = spPr.find(qn('a:effectLst'))  # effectLst must follow ln
    if eff is not None:
        spPr.remove(eff)
        spPr.append(eff)


def shadow(sp, blur=10, dist=3, alpha=14, color='dk2'):
    """Small soft drop shadow. Keep blur 6-16 pt, dist 2-5 pt, alpha 12-18%."""
    spPr = sp._element.spPr
    for e in spPr.findall(qn('a:effectLst')):
        spPr.remove(e)
    eff = etree.SubElement(spPr, qn('a:effectLst'))
    o = etree.SubElement(eff, qn('a:outerShdw'), blurRad=str(blur * 12700), dist=str(dist * 12700),
                         dir='5400000', algn='t', rotWithShape='0')
    clr(o, (color, None, None, alpha))


def shape(slide, kind, x, y, w, h, f=None, ln=None, lw=0.75, dash=None):
    sp = slide.shapes.add_shape(kind, Inches(x), Inches(y), Inches(w), Inches(h))
    if f:
        fill(sp, f)
    else:
        sp.fill.background()
    line(sp, ln, lw, dash)
    sp.text_frame.text = ''
    return sp


def card(slide, x, y, w, h, radius=0.1, outline=('dk2', 20, 80)):
    """White rounded card with a thin muted outline and a small soft shadow."""
    sp = shape(slide, MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h, 'bg1', outline, 0.75)
    sp.adjustments[0] = radius / min(w, h)
    shadow(sp)
    return sp


def textbox(slide, x, y, w, h, anchor=MSO_ANCHOR.TOP):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = anchor
    return tf


def run(par, text, c, bold=False, size=10, italic=False, spc=None, font=None):
    r = par.add_run()
    r.text = text
    r.font.size = Pt(size)
    r.font.bold = bold
    r.font.italic = italic
    if font:
        r.font.name = font
    rPr = r._r.get_or_add_rPr()
    if spc:
        rPr.set('spc', str(spc))  # letter spacing, 1/100 pt
    clr(etree.SubElement(rPr, qn('a:solidFill')), c)
    lat = rPr.find(qn('a:latin'))  # solidFill must come before latin
    if lat is not None:
        rPr.remove(lat)
        rPr.append(lat)
    return r


def bullet(par, c, indent=0.13, char='•'):
    pPr = par._p.get_or_add_pPr()
    pPr.set('marL', str(int(indent * 914400)))
    pPr.set('indent', str(int(-indent * 914400)))
    clr(etree.SubElement(pPr, qn('a:buClr')), c)
    etree.SubElement(pPr, qn('a:buSzPct'), val='110000')
    etree.SubElement(pPr, qn('a:buFont'), typeface='Arial')
    etree.SubElement(pPr, qn('a:buChar'), char=char)


def icon(slide, svg_dir, name, x, y, size, style='bold', color='FFFFFF', cache='/tmp/icons'):
    """Phosphor icon (npm @phosphor-icons/core, assets/<style>/<name>-<style>.svg) as a PNG picture."""
    import cairosvg
    os.makedirs(cache, exist_ok=True)
    fn = f'{cache}/{name}_{style}_{color}.png'
    if not os.path.exists(fn):
        suf = '' if style == 'regular' else '-' + style
        svg = open(f'{svg_dir}/{style}/{name}{suf}.svg').read().replace('currentColor', '#' + color)
        cairosvg.svg2png(bytestring=svg.encode(), write_to=fn, output_width=256, output_height=256)
    return slide.shapes.add_picture(fn, Inches(x), Inches(y), Inches(size), Inches(size))


def set_theme_colours(prs, colours):
    """colours: dict like {'dk2': '17406D', 'accent1': '0F6FC6', ...}. Writes them into the theme's clrScheme."""
    for rel in prs.slide_masters[0].part.rels.values():
        if rel.reltype.endswith('/theme'):
            theme = etree.fromstring(rel.target_part.blob)
            scheme = theme.find('.//' + qn('a:clrScheme'))
            for k, hexv in colours.items():
                el = scheme.find(qn('a:' + k))
                for ch in list(el):
                    el.remove(ch)
                etree.SubElement(el, qn('a:srgbClr'), val=hexv.upper())
            rel.target_part._blob = etree.tostring(theme, xml_declaration=True, encoding='UTF-8', standalone=True)
            return
