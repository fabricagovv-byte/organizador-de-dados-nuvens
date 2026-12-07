import os
from docx import Document
from docx.shared import Cm, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
os.chdir(os.path.dirname(os.path.abspath(__file__)))
d = Document()
s = d.sections[0]
s.page_width, s.page_height = Cm(21), Cm(29.7)
s.left_margin = s.right_margin = Cm(1.5)
s.top_margin, s.bottom_margin = Cm(3.9), Cm(2.6)
s.header_distance, s.footer_distance = Cm(1.05), Cm(0.9)
W = Cm(18)
st = d.styles['Normal']
st.font.name = 'Calibri'
st.font.size = Pt(11)
st.font.color.rgb = RGBColor(0x2b, 0x2f, 0x3a)
st.paragraph_format.space_after = Pt(6)
st.paragraph_format.line_spacing = 1.25
h = s.header.paragraphs[0]
h.add_run().add_picture('hd.png', width=W)
f = s.footer.paragraphs[0]
f.add_run().add_picture('ftbar.png', width=W)
p = s.footer.add_paragraph()
p.paragraph_format.space_before = Pt(4)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('DigitalGov')
r.bold = True
r.font.size = Pt(7.5)
r.font.color.rgb = RGBColor(0x26, 0x30, 0x53)
r = p.add_run('  ·  CNPJ 24.361.188/0001-61  ·  [Endereço completo] · [Cidade/UF] · [CEP]  ·  [Telefone] · [e-mail] · [site]')
r.font.size = Pt(7.5)
r.font.color.rgb = RGBColor(0x6b, 0x73, 0x90)


def para(t, bold=False, align=None, before=0):
    q = d.add_paragraph()
    q.paragraph_format.space_before = Pt(before)
    if align:
        q.alignment = align
    run = q.add_run(t)
    run.bold = bold
    return q


para('[Cidade], ___ de __________ de 2026.', align=WD_ALIGN_PARAGRAPH.RIGHT)
q = para('Ao(À)', bold=True, before=18)
q.add_run('\n[Nome do órgão ou empresa]\n[Setor / A/C]')
q = para('Assunto: ', bold=True, before=12)
q.add_run('[assunto do documento]')
para('Prezados,', before=12)
para('[Texto do documento.]', align=WD_ALIGN_PARAGRAPH.JUSTIFY)
para('Atenciosamente,', before=36)
para('______________________________________', before=40)
q = para('[Nome]', bold=True)
q.add_run('\n[Cargo] · DigitalGov')
d.save('Timbrado-DigitalGov.docx')
