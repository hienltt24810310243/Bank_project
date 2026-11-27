# -*- coding: utf-8 -*-
"""
Script xây dựng Báo cáo Chuyên đề Lập trình .NET chuẩn 100% mẫu EPU (coTan.pdf)
Đề tài: Hệ thống Giao dịch Ngân hàng & Mạng lưới ATM Phân tán (EPU_BankSystem)
Khoa Công nghệ Thông tin - Trường Đại học Điện Lực (EPU)
Giảng viên hướng dẫn: TS. TRẦN TRUNG
Nhóm sinh viên thực hiện:
  1. Lê Thị Thúy Hiền - 24810310243 (Trưởng nhóm)
  2. Nguyễn Minh Đức - 24810310242
  3. Vũ Bình An - 24810310241
Lớp: D19CNPM3 - Khóa: 2024 - 2029
"""

import os
import shutil
import docx
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

DOCS_DIR = r"D:\BCNET\EPU_BankSystem\Docs"
DIAGRAMS_DIR = os.path.join(DOCS_DIR, "generated_diagrams")
UI_DIR = os.path.join(DOCS_DIR, "ui_screenshots")
OUT_DOCX = os.path.join(DOCS_DIR, "BAO_CAO_CHUYEN_DE_LAP_TRINH_NET_EPU.docx")
ARTIFACT_DOCX = r"C:\Users\A S U S\.gemini\antigravity\brain\f0981c24-3441-460b-b268-bb7f1ea81d45\BAO_CAO_CHUYEN_DE_LAP_TRINH_NET_EPU.docx"

doc = docx.Document()

# -------------------------------------------------------------
# 1. PAGE SETUP (Chuẩn quy định ĐH Điện Lực: Trái 3cm, Trên 2cm, Dưới 2cm, Phải 2cm)
# -------------------------------------------------------------
sec_cover = doc.sections[0]
sec_cover.page_width = Inches(8.27)   # A4
sec_cover.page_height = Inches(11.69)
sec_cover.top_margin = Inches(0.79)     # 2 cm
sec_cover.bottom_margin = Inches(0.79)  # 2 cm
sec_cover.left_margin = Inches(1.18)    # 3 cm
sec_cover.right_margin = Inches(0.79)   # 2 cm

# Thiết lập đường viền khung đôi cho trang bìa (chuẩn mẫu EPU)
def set_cover_page_border(section):
    sectPr = section._sectPr
    borders_xml = parse_xml(r'''
        <w:pgBorders %s w:offsetFrom="page">
            <w:top w:val="double" w:sz="12" w:space="24" w:color="000000"/>
            <w:left w:val="double" w:sz="12" w:space="24" w:color="000000"/>
            <w:bottom w:val="double" w:sz="12" w:space="24" w:color="000000"/>
            <w:right w:val="double" w:sz="12" w:space="24" w:color="000000"/>
        </w:pgBorders>
    ''' % nsdecls('w'))
    sectPr.append(borders_xml)

set_cover_page_border(sec_cover)

# Base Style Settings
style_normal = doc.styles['Normal']
style_normal.font.name = 'Times New Roman'
style_normal.font.size = Pt(13)
style_normal.font.color.rgb = RGBColor(0, 0, 0)

# Configure Heading styles for Word Navigation Pane & Auto TOC
for h_name, sz in [('Heading 1', 14), ('Heading 2', 13), ('Heading 3', 13)]:
    h_style = doc.styles[h_name]
    h_style.font.name = 'Times New Roman'
    h_style.font.size = Pt(sz)
    h_style.font.bold = True
    h_style.font.color.rgb = RGBColor(0, 0, 0)

# Helper XML functions
def set_cell_border(cell, top='single', bottom='single', left='single', right='single', sz='4', color='000000'):
    tcPr = cell._tc.get_or_add_tcPr()
    xml = f'''
        <w:tcBorders {nsdecls("w")}>
            <w:top w:val="{top}" w:sz="{sz}" w:space="0" w:color="{color}"/>
            <w:left w:val="{left}" w:sz="{sz}" w:space="0" w:color="{color}"/>
            <w:bottom w:val="{bottom}" w:sz="{sz}" w:space="0" w:color="{color}"/>
            <w:right w:val="{right}" w:sz="{sz}" w:space="0" w:color="{color}"/>
        </w:tcBorders>
    '''
    tcPr.append(parse_xml(xml))

def set_cell_shading(cell, color_hex="F1F5F9"):
    tcPr = cell._tc.get_or_add_tcPr()
    shd_xml = f'<w:shd {nsdecls("w")} w:fill="{color_hex}"/>'
    tcPr.append(parse_xml(shd_xml))

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(f'''
        <w:tcMar {nsdecls("w")}>
            <w:top w:w="{top}" w:type="dxa"/>
            <w:bottom w:w="{bottom}" w:type="dxa"/>
            <w:left w:w="{left}" w:type="dxa"/>
            <w:right w:w="{right}" w:type="dxa"/>
        </w:tcMar>
    ''')
    tcPr.append(tcMar)

# Paragraph helpers
def add_p(text='', align=WD_ALIGN_PARAGRAPH.JUSTIFY, bold=False, italic=False, size=13, space_before=0, space_after=5, line_spacing=1.3, indent=True):
    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = line_spacing
    if indent:
        p.paragraph_format.first_line_indent = Inches(0.5)
    if text:
        run = p.add_run(text)
        run.font.name = 'Times New Roman'
        run.font.size = Pt(size)
        run.font.bold = bold
        run.font.italic = italic
        run.font.color.rgb = RGBColor(0, 0, 0)
    return p

def add_heading_1(title):
    p = doc.add_paragraph(style='Heading 1')
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(14)
    p.paragraph_format.space_after = Pt(12)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(title)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(14)
    run.font.bold = True
    run.font.color.rgb = RGBColor(0, 0, 0)
    return p

def add_heading_2(title):
    p = doc.add_paragraph(style='Heading 2')
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.first_line_indent = Inches(0)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(title)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(13)
    run.font.bold = True
    run.font.color.rgb = RGBColor(0, 0, 0)
    return p

def add_heading_3(title):
    p = doc.add_paragraph(style='Heading 3')
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.first_line_indent = Inches(0)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(title)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(13)
    run.font.bold = True
    run.font.color.rgb = RGBColor(0, 0, 0)
    return p

def add_bullet(text, level=0):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.line_spacing = 1.3
    p.paragraph_format.left_indent = Inches(0.25 * (level + 1))
    p.paragraph_format.first_line_indent = Inches(-0.15)
    run = p.add_run(f"• {text}")
    run.font.name = 'Times New Roman'
    run.font.size = Pt(13)
    run.font.color.rgb = RGBColor(0, 0, 0)
    return p

def add_figure(img_path, caption, width=Inches(5.5)):
    if img_path.endswith('.jpg') and not os.path.exists(img_path):
        png_path = img_path[:-4] + '.png'
        if os.path.exists(png_path):
            img_path = png_path
    if os.path.exists(img_path):
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.space_before = Pt(6)
        p_img.paragraph_format.space_after = Pt(3)
        p_img.paragraph_format.keep_with_next = True
        run_img = p_img.add_run()
        run_img.add_picture(img_path, width=width)
        
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_before = Pt(2)
        p_cap.paragraph_format.space_after = Pt(10)
        run_cap = p_cap.add_run(caption)
        run_cap.font.name = 'Times New Roman'
        run_cap.font.size = Pt(12)
        run_cap.font.italic = True
        run_cap.font.color.rgb = RGBColor(0, 0, 0)
    else:
        add_p(f"[Hình ảnh chưa tìm thấy: {img_path}]", align=WD_ALIGN_PARAGRAPH.CENTER, italic=True)

def add_table_caption(caption):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(caption)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(12)
    run.font.italic = True
    run.font.color.rgb = RGBColor(0, 0, 0)
    return p

def add_usecase_spec_table(caption, uc_id, uc_name, actor, trigger, pre_cond, main_flow_steps, alt_flow_steps, post_cond):
    add_table_caption(caption)
    
    rows_data = [
        ("Mã Use Case", uc_id),
        ("Tên Use Case", uc_name),
        ("Tác nhân (Actor)", actor),
        ("Tác nhân kích hoạt", trigger),
        ("Tiền điều kiện (Pre-conditions)", pre_cond),
        ("Luồng sự kiện chính (Main Flow)", "\n".join([f"{i+1}. {step}" for i, step in enumerate(main_flow_steps)])),
        ("Luồng sự kiện rẽ nhánh / ngoại lệ (Alternative Flows)", "\n".join([f"• {step}" for step in alt_flow_steps])),
        ("Hậu điều kiện (Post-conditions)", post_cond)
    ]
    
    table = doc.add_table(rows=len(rows_data), cols=2)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    
    for r_idx, (lbl, val) in enumerate(rows_data):
        row = table.rows[r_idx]
        
        c0 = row.cells[0]
        c0.width = Inches(1.8)
        set_cell_border(c0)
        set_cell_shading(c0, "F1F5F9")
        set_cell_margins(c0, top=80, bottom=80, left=120, right=120)
        p0 = c0.paragraphs[0]
        p0.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p0.paragraph_format.space_before = Pt(0)
        p0.paragraph_format.space_after = Pt(2)
        r0 = p0.add_run(lbl)
        r0.font.name = 'Times New Roman'
        r0.font.size = Pt(11)
        r0.font.bold = True
        
        c1 = row.cells[1]
        c1.width = Inches(4.5)
        set_cell_border(c1)
        set_cell_margins(c1, top=80, bottom=80, left=120, right=120)
        p1 = c1.paragraphs[0]
        p1.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p1.paragraph_format.space_before = Pt(0)
        p1.paragraph_format.space_after = Pt(2)
        p1.paragraph_format.line_spacing = 1.15
        r1 = p1.add_run(val)
        r1.font.name = 'Times New Roman'
        r1.font.size = Pt(11)
        
    p_spacer = doc.add_paragraph()
    p_spacer.paragraph_format.space_after = Pt(6)

print("Starting to write BAO_CAO_CHUYEN_DE_LAP_TRINH_NET_EPU.docx...")

# =============================================================
# TRANG 1: TRANG BÌA (CHUẨN 100% MẪU EPU / CÔ TÂN)
# =============================================================
add_p('BỘ CÔNG THƯƠNG', align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, size=13, space_after=2, indent=False)
add_p('TRƯỜNG ĐẠI HỌC ĐIỆN LỰC', align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, size=14, space_after=2, indent=False)
add_p('KHOA CÔNG NGHỆ THÔNG TIN', align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, size=14, space_after=14, indent=False)

logo_path = os.path.join(DOCS_DIR, "epu_logo.bmp")
if os.path.exists(logo_path):
    p_logo = doc.add_paragraph()
    p_logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_logo.paragraph_format.space_after = Pt(14)
    p_logo.add_run().add_picture(logo_path, width=Inches(1.65))

add_p('BÁO CÁO CHUYÊN ĐỀ HỌC PHẦN', align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, size=14, space_after=4, indent=False)
add_p('LẬP TRÌNH .NET', align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, size=15, space_after=14, indent=False)

add_p('ĐỀ TÀI:', align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, size=13, space_after=4, indent=False)
add_p('PHÁT TRIỂN PHẦN MỀM DESKTOP APPLICATION', align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, size=14, space_after=4, indent=False)
add_p('ĐỂ QUẢN LÝ HỆ THỐNG GIAO DỊCH NGÂN HÀNG VÀ', align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, size=14, space_after=4, indent=False)
add_p('MẠNG LƯỚI ATM PHÂN TÁN', align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, size=14, space_after=24, indent=False)

# Bảng thông tin giảng viên & sinh viên
tbl_info = doc.add_table(rows=6, cols=2)
tbl_info.alignment = WD_TABLE_ALIGNMENT.CENTER
tbl_info.autofit = False

info_data = [
    ("Giảng viên hướng dẫn", ": TS. TRẦN TRUNG"),
    ("Sinh viên thực hiện", ": LÊ THỊ THÚY HIỀN (24810310243) - Trưởng nhóm\n  NGUYỄN MINH ĐỨC (24810310242)\n  VŨ BÌNH AN (24810310241)"),
    ("Ngành", ": CÔNG NGHỆ THÔNG TIN"),
    ("Chuyên ngành", ": CÔNG NGHỆ PHẦN MỀM"),
    ("Lớp", ": D19CNPM3"),
    ("Khóa", ": 2024 - 2029")
]

for idx, (label, val) in enumerate(info_data):
    row = tbl_info.rows[idx]
    
    cell_lbl = row.cells[0]
    cell_lbl.width = Inches(2.2)
    p_l = cell_lbl.paragraphs[0]
    p_l.paragraph_format.space_after = Pt(3)
    p_l.paragraph_format.space_before = Pt(0)
    p_l.paragraph_format.first_line_indent = Inches(0)
    run_l = p_l.add_run(label)
    run_l.font.name = 'Times New Roman'
    run_l.font.size = Pt(13)
    run_l.font.bold = True
    
    cell_val = row.cells[1]
    cell_val.width = Inches(4.3)
    p_v = cell_val.paragraphs[0]
    p_v.paragraph_format.space_after = Pt(3)
    p_v.paragraph_format.space_before = Pt(0)
    p_v.paragraph_format.first_line_indent = Inches(0)
    run_v = p_v.add_run(val)
    run_v.font.name = 'Times New Roman'
    run_v.font.size = Pt(13)
    run_v.font.bold = True if idx in [0, 2, 4] else False

add_p('Hà Nội, tháng 11 năm 2026', align=WD_ALIGN_PARAGRAPH.CENTER, italic=True, size=13, space_before=32, indent=False)

# =============================================================
# NGẮT SECTION 2 (BỎ VIỀN ĐÔI TRANG BÌA CHO CÁC TRANG SAU)
# =============================================================
sec_body = doc.add_section()
sec_body.page_width = Inches(8.27)
sec_body.page_height = Inches(11.69)
sec_body.top_margin = Inches(0.79)
sec_body.bottom_margin = Inches(0.79)
sec_body.left_margin = Inches(1.18)
sec_body.right_margin = Inches(0.79)

sectPr_body = sec_body._sectPr
borders_empty = parse_xml(r'''
    <w:pgBorders %s w:offsetFrom="page">
        <w:top w:val="none"/>
        <w:left w:val="none"/>
        <w:bottom w:val="none"/>
        <w:right w:val="none"/>
    </w:pgBorders>
''' % nsdecls('w'))
sectPr_body.append(borders_empty)

# Header & Footer: Page Number in footer
footer = sec_body.footer
f_p = footer.paragraphs[0]
f_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
f_run = f_p.add_run()
f_run.font.name = 'Times New Roman'
f_run.font.size = Pt(10)
f_run.font.color.rgb = RGBColor(100, 100, 100)

fldChar1 = parse_xml(r'<w:fldChar %s w:fldCharType="begin"/>' % nsdecls('w'))
instrText = parse_xml(r'<w:instrText %s xml:space="preserve"> PAGE </w:instrText>' % nsdecls('w'))
fldChar2 = parse_xml(r'<w:fldChar %s w:fldCharType="separate"/>' % nsdecls('w'))
fldChar3 = parse_xml(r'<w:fldChar %s w:fldCharType="end"/>' % nsdecls('w'))
f_run._r.append(fldChar1)
f_run._r.append(instrText)
f_run._r.append(fldChar2)
f_run._r.append(fldChar3)

# =============================================================
# TRANG 2: PHIẾU CHẤM ĐIỂM
# =============================================================
add_heading_1('PHIẾU CHẤM ĐIỂM BÁO CÁO CHUYÊN ĐỀ')

add_p('1. Bảng phân công nhiệm vụ và kết quả thực hiện của sinh viên:', bold=True, size=13, space_after=6, indent=False)

tbl_score1 = doc.add_table(rows=4, cols=5)
tbl_score1.alignment = WD_TABLE_ALIGNMENT.CENTER
tbl_score1.autofit = False

headers1 = ['STT', 'Họ và tên sinh viên / MSSV', 'Nội dung thực hiện chi tiết', 'Điểm', 'Chữ ký']
widths1 = [Inches(0.5), Inches(1.8), Inches(3.0), Inches(0.6), Inches(0.6)]

for c_idx, (h, w) in enumerate(zip(headers1, widths1)):
    cell = tbl_score1.cell(0, c_idx)
    cell.width = w
    cell.text = h
    set_cell_border(cell)
    set_cell_shading(cell, "E2E8F0")
    set_cell_margins(cell, top=100, bottom=100, left=100, right=100)
    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.runs[0].font.name = 'Times New Roman'
    p.runs[0].font.size = Pt(11)
    p.runs[0].font.bold = True

rows_sv = [
    ("1", "Lê Thị Thúy Hiền\n(Trưởng nhóm)\nMSSV: 24810310243",
     "• Thiết kế CSDL SQL Server 8 bảng quan hệ.\n• Xây dựng tầng DAO DatabaseHelper (ADO.NET).\n• Phát triển kiến trúc mạng Socket TCP đa luồng (C#).\n• Xây dựng trung tâm điều hành giám sát ATM NOC (FormServerDashboard).\n• Thiết kế vỏ Kiosk ATM (Form1) & Màn hình Đăng nhập (UcScreenLogin)."),
    ("2", "Nguyễn Minh Đức\nMSSV: 24810310242",
     "• Phát triển Màn hình Menu tính năng chính & Vấn tin số dư (UcScreenMenu).\n• Phát triển Phân hệ Rút tiền mặt ATM (UcScreenWithdraw) kèm thuật toán trừ tiền khay.\n• Phát triển Phân hệ Chuyển khoản 24/7 (UcScreenTransfer) xác thực danh tính.\n• Cài đặt cơ chế khóa đồng thời Row-Level Lock (WITH (UPDLOCK, ROWLOCK)) chống rút tiền trùng."),
    ("3", "Vũ Bình An\nMSSV: 24810310241",
     "• Phát triển Phân hệ Truy vấn lịch sử giao dịch (UcScreenHistory) TOP 5 biến động số dư.\n• Phát triển Phân hệ Đổi mã PIN thẻ ATM (UcScreenChangePin) xác thực 2 lớp.\n• Thiết kế giao diện & hệ thống In biên lai nhiệt (FormReceipt) kèm xuất file Notepad.\n• Chuẩn hóa đồ họa UI/UX cho toàn bộ ATM Client.")
]

for r_idx, (stt, ten, nd) in enumerate(rows_sv, start=1):
    for c_idx, val in enumerate([stt, ten, nd, "", ""]):
        cell = tbl_score1.cell(r_idx, c_idx)
        cell.width = widths1[c_idx]
        cell.text = val
        set_cell_border(cell)
        set_cell_margins(cell, top=80, bottom=80, left=100, right=100)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER if c_idx in [0, 3, 4] else WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.line_spacing = 1.15
        for run in p.runs:
            run.font.name = 'Times New Roman'
            run.font.size = Pt(10.5)

add_p('', space_after=10, indent=False)
add_p('2. Đánh giá và xác nhận của Giảng viên chấm điểm:', bold=True, size=13, space_after=6, indent=False)

tbl_score2 = doc.add_table(rows=3, cols=3)
tbl_score2.alignment = WD_TABLE_ALIGNMENT.CENTER
tbl_score2.autofit = False
headers2 = ['Họ và tên giảng viên', 'Chữ ký', 'Ghi chú / Nhận xét']
widths2 = [Inches(2.5), Inches(1.5), Inches(2.5)]

for c_idx, (h, w) in enumerate(zip(headers2, widths2)):
    cell = tbl_score2.cell(0, c_idx)
    cell.width = w
    cell.text = h
    set_cell_border(cell)
    set_cell_shading(cell, "E2E8F0")
    set_cell_margins(cell, top=100, bottom=100, left=100, right=100)
    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.runs[0].font.name = 'Times New Roman'
    p.runs[0].font.size = Pt(11)
    p.runs[0].font.bold = True

for r_idx, gv in enumerate(["Giảng viên chấm 1: TS. TRẦN TRUNG", "Giảng viên chấm 2:"], start=1):
    for c_idx, val in enumerate([gv, "", ""]):
        cell = tbl_score2.cell(r_idx, c_idx)
        cell.width = widths2[c_idx]
        cell.text = val
        set_cell_border(cell)
        set_cell_margins(cell, top=120, bottom=120, left=100, right=100)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT if c_idx == 0 else WD_ALIGN_PARAGRAPH.CENTER
        for run in p.runs:
            run.font.name = 'Times New Roman'
            run.font.size = Pt(11)

doc.add_page_break()

# =============================================================
# TRANG 3: MỤC LỤC
# =============================================================
add_heading_1('MỤC LỤC')

# Nhúng mã trường Word TOC Native
p_toc_field = doc.add_paragraph()
p_toc_field.paragraph_format.space_before = Pt(0)
p_toc_field.paragraph_format.space_after = Pt(4)
fld_toc = parse_xml(r'<w:fldSimple %s w:instr="TOC \o &quot;1-3&quot; \h \z \u"/>' % nsdecls('w'))
p_toc_field._p.append(fld_toc)

muc_luc_items = [
    ("LỜI MỞ ĐẦU", "1"),
    ("CHƯƠNG 1: KHẢO SÁT HIỆN TRẠNG VÀ XÁC LẬP DỰ ÁN", "2"),
    ("  1.1. Khảo sát hiện trạng", "2"),
    ("    1.1.1. Giới thiệu về Ngân hàng TMCP Điện Lực (EPU Bank)", "2"),
    ("    1.1.2. Quy trình hoạt động nghiệp vụ", "3"),
    ("    1.1.3. Ưu nhược điểm của hệ thống hiện tại", "5"),
    ("  1.2. Xác lập dự án", "6"),
    ("    1.2.1. Mục tiêu của dự án mới", "6"),
    ("    1.2.2. Yêu cầu hệ thống mới", "7"),
    ("      a. Yêu cầu về phần mềm", "7"),
    ("      b. Yêu cầu phi chức năng", "8"),
    ("    1.2.3. Phạm vi thực hiện dự án", "9"),
    ("    1.2.4. Ước tính chi phí đầu tư", "9"),
    ("CHƯƠNG 2: PHÂN TÍCH THIẾT KẾ HỆ THỐNG", "11"),
    ("  2.1. Xác định các Actor và Usecase tổng quát của hệ thống", "11"),
    ("    2.1.1. Actor và Usecase tổng quát", "11"),
    ("  2.2. Phân tích, thiết kế chi tiết từng chức năng của hệ thống", "13"),
    ("    2.2.1. Chức năng Đăng nhập thẻ ATM & xác thực mã PIN", "13"),
    ("    2.2.2. Chức năng Vấn tin số dư tài khoản", "16"),
    ("    2.2.3. Chức năng Rút tiền mặt tại ATM (Row-Level Lock)", "18"),
    ("    2.2.4. Chức năng Chuyển khoản liên tài khoản 24/7", "22"),
    ("    2.2.5. Chức năng Đổi mã PIN thẻ ATM", "26"),
    ("    2.2.6. Chức năng Truy vấn lịch sử giao dịch", "29"),
    ("    2.2.7. Chức năng In và xuất biên lai in nhiệt", "32"),
    ("    2.2.8. Chức năng Giám sát trung tâm mạng lưới trạm ATM (NOC Dashboard)", "35"),
    ("    2.2.9. Chức năng Đặt chế độ bảo trì trạm ATM từ xa", "38"),
    ("    2.2.10. Chức năng Nạp quỹ tiền mặt ATM (Tiếp quỹ máy ATM)", "41"),
    ("    2.2.11. Chức năng Heartbeat & Tự phục hồi kết nối", "44"),
    ("    2.2.12. Chức năng Khóa thẻ tự động khi nhập sai mã PIN 3 lần", "47"),
    ("  2.3. Biểu đồ lớp hệ thống (Class Diagram)", "50"),
    ("CHƯƠNG 3: GIAO DIỆN SẢN PHẨM", "52"),
    ("  3.1. Giao diện Đăng nhập thẻ ATM & Bàn phím số PINPad trên Vỏ máy Kiosk", "52"),
    ("  3.2. Giao diện Menu tính năng chính & Hiển thị số dư tài khoản", "53"),
    ("  3.3. Giao diện Rút tiền mặt với hạn mức chọn nhanh và khay tiền", "54"),
    ("  3.4. Giao diện Chuyển khoản liên tài khoản 24/7 xác thực danh tính", "55"),
    ("  3.5. Giao diện Đổi mã PIN thẻ ATM bảo mật", "56"),
    ("  3.6. Giao diện Truy vấn lịch sử giao dịch & Preview Biên lai in nhiệt", "57"),
    ("  3.7. Giao diện Hóa đơn sao kê in nhiệt xuất ra file Notepad", "58"),
    ("  3.8. Giao diện Bảng điều khiển giám sát mạng lưới ATM NOC Dashboard", "59"),
    ("  3.9. Giao diện Hộp thoại Đặt chế độ bảo trì trạm ATM từ xa", "60"),
    ("  3.10. Giao diện Hộp thoại Nạp quỹ tiền mặt máy ATM (Tiếp quỹ)", "61"),
    ("  3.11. Cấu trúc tổ chức Solution trong Visual Studio 2022", "62"),
    ("KẾT LUẬN", "63"),
    ("DANH MỤC TÀI LIỆU THAM KHẢO", "64")
]

for title, page in muc_luc_items:
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(1)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.15
    is_main = title.startswith("CHƯƠNG") or title in ["LỜI MỞ ĐẦU", "KẾT LUẬN", "DANH MỤC TÀI LIỆU THAM KHẢO"]
    
    dots_count = max(4, 76 - len(title))
    dots = " ." * (dots_count // 2)
    line_text = f"{title}{dots} {page}"
    
    run = p.add_run(line_text)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(12)
    run.font.bold = is_main

doc.add_page_break()

# =============================================================
# TRANG 4: DANH MỤC HÌNH ẢNH & DANH MỤC BẢNG BIỂU
# =============================================================
add_heading_1('DANH MỤC HÌNH ẢNH')

hinh_anh_items = [
    ("Hình 1.1: Trạm máy rút tiền tự động ATM Ngân hàng TMCP Điện Lực (EPU Bank)", "3"),
    ("Hình 2.1.1: Biểu đồ Use case tổng quát của toàn hệ thống", "12"),
    ("Hình 2.2.1: Biểu đồ Use case chức năng Đăng nhập", "14"),
    ("Hình 2.2.2: Biểu đồ trình tự chức năng Đăng nhập thẻ & xác thực PIN", "15"),
    ("Hình 2.2.3: Biểu đồ Use case chức năng Vấn tin số dư", "16"),
    ("Hình 2.2.4: Biểu đồ trình tự chức năng Vấn tin số dư", "17"),
    ("Hình 2.2.5: Biểu đồ Use case chức năng Rút tiền mặt tại ATM", "19"),
    ("Hình 2.2.6: Biểu đồ trình tự chức năng Rút tiền mặt (Row-Level Locking)", "21"),
    ("Hình 2.2.7: Biểu đồ Use case chức năng Chuyển khoản liên tài khoản", "23"),
    ("Hình 2.2.8: Biểu đồ trình tự chức năng Chuyển khoản (SqlTransaction kép)", "25"),
    ("Hình 2.2.9: Biểu đồ Use case chức năng Đổi mã PIN thẻ ATM", "27"),
    ("Hình 2.2.10: Biểu đồ trình tự chức năng Đổi mã PIN thẻ ATM", "28"),
    ("Hình 2.2.11: Biểu đồ Use case chức năng Truy vấn lịch sử giao dịch", "30"),
    ("Hình 2.2.12: Biểu đồ trình tự chức năng Truy vấn lịch sử giao dịch", "31"),
    ("Hình 2.2.13: Biểu đồ Use case chức năng In và xuất biên lai in nhiệt", "33"),
    ("Hình 2.2.14: Biểu đồ trình tự chức năng In và xuất biên lai ra Notepad", "34"),
    ("Hình 2.2.15: Biểu đồ Use case chức năng Giám sát trung tâm mạng lưới ATM NOC", "36"),
    ("Hình 2.2.16: Biểu đồ trình tự chức năng Giám sát trung tâm trạm ATM NOC", "37"),
    ("Hình 2.2.17: Biểu đồ Use case chức năng Đặt chế độ bảo trì trạm ATM từ xa", "39"),
    ("Hình 2.2.18: Biểu đồ trình tự chức năng Đặt chế độ bảo trì ATM từ xa", "40"),
    ("Hình 2.2.19: Biểu đồ Use case chức năng Tiếp quỹ tiền mặt ATM", "42"),
    ("Hình 2.2.20: Biểu đồ trình tự chức năng Nạp quỹ tiền mặt ATM", "43"),
    ("Hình 2.2.21: Biểu đồ Use case chức năng Heartbeat & Tự phục hồi kết nối", "45"),
    ("Hình 2.2.22: Biểu đồ trình tự chức năng Heartbeat & Tự phục hồi kết nối", "46"),
    ("Hình 2.2.23: Biểu đồ Use case chức năng Khóa thẻ tự động khi sai PIN 3 lần", "48"),
    ("Hình 2.2.24: Biểu đồ trình tự chức năng Khóa thẻ tự động khi sai PIN 3 lần", "49"),
    ("Hình 2.2.26: Biểu đồ lớp hệ thống (Class Diagram)", "51"),
    ("Hình 3.1: Giao diện Đăng nhập thẻ ATM & Bàn phím số PINPad trên Vỏ máy Kiosk", "52"),
    ("Hình 3.2: Giao diện Menu tính năng chính & Hiển thị số dư tài khoản", "53"),
    ("Hình 3.3: Giao diện Rút tiền mặt với các phím tắt chọn nhanh và khay tiền", "54"),
    ("Hình 3.4: Giao diện Chuyển khoản liên tài khoản 24/7 với xác thực danh tính", "55"),
    ("Hình 3.5: Giao diện Đổi mã PIN thẻ ATM bảo mật", "56"),
    ("Hình 3.6: Giao diện Truy vấn lịch sử 5 giao dịch gần nhất & Preview Biên lai nhiệt", "57"),
    ("Hình 3.7: Hóa đơn biên lai sao kê in nhiệt xuất ra file Notepad", "58"),
    ("Hình 3.8: Bảng điều khiển giám sát mạng lưới ATM NOC Server Dashboard", "59"),
    ("Hình 3.9: Hộp thoại Modal Đặt chế độ bảo trì trạm ATM từ xa", "60"),
    ("Hình 3.10: Hộp thoại Modal Nạp quỹ tiền mặt (Tiếp quỹ các mệnh giá vào khay ATM)", "61"),
    ("Hình 3.11: Cấu trúc tổ chức Solution 3 tầng trong Visual Studio 2022", "62")
]

for title, page in hinh_anh_items:
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(1)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.15
    dots_count = max(4, 76 - len(title))
    dots = " ." * (dots_count // 2)
    run = p.add_run(f"{title}{dots} {page}")
    run.font.name = 'Times New Roman'
    run.font.size = Pt(12)

add_p('', space_after=12, indent=False)
add_heading_1('DANH MỤC BẢNG BIỂU')

bang_bieu_items = [
    ("Bảng 1.2.4: Bảng ước tính chi phí đầu tư phát triển hệ thống", "10"),
    ("Bảng 2.1.1: Bảng tổng hợp các Actor và Usecase tổng quát của hệ thống", "11"),
    ("Bảng 2.2.1: Đặc tả Use Case Đăng nhập thẻ ATM & xác thực mã PIN", "13"),
    ("Bảng 2.2.2: Đặc tả Use Case Vấn tin số dư tài khoản", "16"),
    ("Bảng 2.2.3: Đặc tả Use Case Rút tiền mặt tại ATM", "18"),
    ("Bảng 2.2.4: Đặc tả Use Case Chuyển khoản liên tài khoản 24/7", "22"),
    ("Bảng 2.2.5: Đặc tả Use Case Đổi mã PIN thẻ ATM", "26"),
    ("Bảng 2.2.6: Đặc tả Use Case Truy vấn lịch sử giao dịch", "29"),
    ("Bảng 2.2.7: Đặc tả Use Case In và xuất biên lai in nhiệt", "32"),
    ("Bảng 2.2.8: Đặc tả Use Case Giám sát trung tâm mạng lưới trạm ATM NOC", "35"),
    ("Bảng 2.2.9: Đặc tả Use Case Đặt chế độ bảo trì trạm ATM từ xa", "38"),
    ("Bảng 2.2.10: Đặc tả Use Case Nạp quỹ tiền mặt ATM (Tiếp quỹ)", "41"),
    ("Bảng 2.2.11: Đặc tả Use Case Heartbeat & Tự phục hồi kết nối", "44"),
    ("Bảng 2.2.12: Đặc tả Use Case Khóa thẻ tự động khi nhập sai mã PIN 3 lần", "47")
]

for title, page in bang_bieu_items:
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(1)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.15
    dots_count = max(4, 76 - len(title))
    dots = " ." * (dots_count // 2)
    run = p.add_run(f"{title}{dots} {page}")
    run.font.name = 'Times New Roman'
    run.font.size = Pt(12)

doc.add_page_break()

# =============================================================
# LỜI MỞ ĐẦU
# =============================================================
add_heading_1('LỜI MỞ ĐẦU')

add_p('Thành công không bao giờ đến một cách đơn độc mà luôn gắn liền với sự hỗ trợ, giúp đỡ tận tình từ nhiều phía, dù ít hay nhiều, trực tiếp hay gián tiếp. Trong suốt quá trình học tập và rèn luyện dưới mái trường Đại học Điện Lực, nhóm chúng em đã nhận được sự quan tâm sâu sắc, sự dìu dắt quý báu của quý thầy cô, gia đình và bạn bè. Với lòng biết ơn chân thành và sâu sắc nhất, chúng em xin trân trọng gửi lời cảm ơn đến Ban Giám hiệu cùng toàn thể quý thầy cô tại Khoa Công nghệ Thông tin - Trường Đại học Điện Lực. Nhờ vào sự truyền đạt kiến thức nhiệt huyết và nền tảng học thuật vững chắc của thầy cô, chúng em đã tích lũy được những hành trang tri thức vô cùng giá trị cho nghề nghiệp tương lai.', indent=True)

add_p('Đặc biệt, trong khuôn khổ học phần "Lập trình .NET", chúng em đã được tiếp cận với một công nghệ phát triển phần mềm hiện đại, có tính ứng dụng thực tiễn rất cao trong môi trường doanh nghiệp. Chúng em xin bày tỏ lòng biết ơn sâu sắc nhất tới thầy hướng dẫn - TS. TRẦN TRUNG, người đã luôn tận tâm chỉ dẫn, gợi mở tư duy kiến trúc hệ thống và đưa ra những lời khuyên chuyên môn sâu sắc trong suốt quá trình nhóm lên ý tưởng và hiện thực hóa đề tài. Nhờ sự động viên và định hướng khoa học của Thầy, nhóm nghiên cứu đã vượt qua những thách thức kỹ thuật phức tạp như lập trình đa luồng Socket TCP/IP, giải quyết triệt để xung đột truy cập đồng thời (Concurrency Race Condition) và đồng bộ dữ liệu giao dịch tài chính.', indent=True)

add_p('Đề tài "Phát triển phần mềm Desktop Application để quản lý hệ thống giao dịch ngân hàng và mạng lưới ATM phân tán" là kết quả của sự nỗ lực làm việc nhóm nghiêm túc và say mê nghiên cứu công nghệ. Dù nhóm đã cố gắng vận dụng tối đa kiến thức đã học để hoàn thiện hệ thống một cách chỉn chu nhất, song do hạn chế về thời gian cũng như kinh nghiệm thực tế, báo cáo khó tránh khỏi những thiếu sót nhất định. Nhóm chúng em rất mong nhận được những ý kiến đóng góp, nhận xét và chỉ dẫn quý báu từ thầy hướng dẫn TS. TRẦN TRUNG và Hội đồng đánh giá chuyên môn để sản phẩm ngày càng hoàn thiện hơn.', indent=True)

add_p('Chúng em xin kính chúc Thầy luôn dồi dào sức khỏe, hạnh phúc và gặt hái thêm nhiều thành công rực rỡ trong sự nghiệp nghiên cứu khoa học và đào tạo các thế hệ kỹ sư công nghệ tương lai!', indent=True)

doc.add_page_break()

# =============================================================
# CHƯƠNG 1: KHẢO SÁT HIỆN TRẠNG VÀ XÁC LẬP DỰ ÁN
# =============================================================
add_heading_1('CHƯƠNG 1: KHẢO SÁT HIỆN TRẠNG VÀ XÁC LẬP DỰ ÁN')

add_heading_2('1.1. Khảo sát hiện trạng.')

add_heading_3('1.1.1. Giới thiệu về Ngân hàng TMCP Điện Lực (EPU Bank).')
add_p('Xuất phát từ nhu cầu cung cấp các giải pháp tài chính số hiện đại, an toàn và tiện lợi cho cộng đồng cán bộ, giảng viên, sinh viên trường Đại học Điện Lực cũng như các đối tác kinh tế, Ngân hàng Thương mại Cổ phần Điện Lực (EPU Bank) đã định hướng phát triển mạng lưới máy giao dịch tự động ATM (Automated Teller Machine) đóng vai trò nòng cốt trong chiến lược số hóa dịch vụ khách hàng 24/7.')

add_p('Thông tin chung về tổ chức:', bold=True, indent=False)
add_bullet('Tên đơn vị: Ngân hàng Thương mại Cổ phần Điện Lực (EPU Bank).')
add_bullet('Thời gian phục vụ giao dịch: Hoạt động liên tục 24/7 đối với toàn bộ mạng lưới trạm ATM Kiosk.')
add_bullet('Địa chỉ Hội sở chính: Số 235 đường Hoàng Quốc Việt, phường Cổ Nhuế 1, quận Bắc Từ Liêm, thành phố Hà Nội.')
add_bullet('Đường dây nóng hỗ trợ khách hàng (Hotline): 1900 1234 - Hỗ trợ kỹ thuật mạng lưới ATM: 0912 345 678.')
add_bullet('Hộp thư điện tử liên hệ: contact@epubank.edu.vn - Website: https://www.epu.edu.vn.')

add_figure(os.path.join(UI_DIR, "hinh_1_1_tram_atm.png"), "Hình 1.1: Trạm máy rút tiền tự động ATM Ngân hàng TMCP Điện Lực (EPU Bank)", width=Inches(5.2))

add_p('Cơ cấu tổ chức và phân quyền quản trị:', bold=True, indent=False)
add_bullet('Trung tâm Giám sát và Điều hành Mạng lưới (NOC - Network Operations Center): Chịu trách nhiệm trực tiếp trong việc vận hành máy chủ trung tâm (Core Server), giám sát tình trạng hoạt động kết nối Socket của các trạm ATM, theo dõi hạn mức tiền mặt trong khay tiền, kích hoạt chế độ bảo trì từ xa và thực hiện tiếp quỹ định kỳ.')
add_bullet('Khách hàng sử dụng dịch vụ (Customer): Chủ thẻ thanh toán nội địa EPU Bank, được cấp thẻ vật lý và mã bí mật cá nhân (PIN 6 số) để chủ động thực hiện các giao dịch tài chính tự phục vụ tại bất kỳ cây ATM nào thuộc hệ thống.')

add_heading_3('1.1.2. Quy trình hoạt động nghiệp vụ.')
add_p('Quy trình xử lý giao dịch tại trạm ATM được thiết kế tuân thủ nghiêm ngặt các tiêu chuẩn an toàn thanh toán ngân hàng quốc tế, trải qua 7 bước chuẩn sau:')

add_p('Bước 1: Tiếp nhận thẻ và xác thực sơ bộ thẻ vật lý.', bold=True, indent=False)
add_p('Khách hàng đưa thẻ ATM vào khe cắm đọc thẻ của máy Kiosk ATM. Đầu đọc thẻ nhận dạng số thẻ (Card Number), kiểm tra tính hợp lệ về cấu trúc số thẻ và truyền tín hiệu kích hoạt màn hình yêu cầu khách hàng nhập mã PIN 6 chữ số.')

add_p('Bước 2: Xác minh danh tính chủ thẻ và kiểm tra an ninh.', bold=True, indent=False)
add_p('Mã PIN sau khi khách hàng nhập qua bàn phím ảo/bàn phím số PinPad được máy ATM Client đóng gói theo bản tin Socket TCP và gửi về máy chủ trung tâm (Core Server). Máy chủ đối chiếu dữ liệu trong bảng TheATM: nếu thẻ đã bị khóa (IsLocked = 1), hệ thống từ chối phục vụ ngay lập tức; nếu mã PIN không đúng, biến đếm số lần sai PIN tăng thêm 1 (nếu đạt mốc 3 lần liên tiếp, hệ thống lập tức khóa thẻ tự động để phòng chống tin tặc dò mã); nếu mã PIN chính xác, số lần sai được hoàn nguyên về 0 và Client chuyển sang màn hình Menu chính.')

add_p('Bước 3: Lựa chọn dịch vụ giao dịch.', bold=True, indent=False)
add_p('Khách hàng tương tác với màn hình cảm ứng để lựa chọn 1 trong 5 dịch vụ nghiệp vụ chính: Vấn tin số dư tài khoản, Rút tiền mặt, Chuyển khoản 24/7 sang tài khoản khác, Đổi mã PIN thẻ, hoặc Truy vấn lịch sử 5 giao dịch gần nhất.')

add_p('Bước 4: Kiểm tra điều kiện thực hiện giao dịch.', bold=True, indent=False)
add_p('Đối với giao dịch rút tiền mặt hoặc chuyển khoản, máy chủ trung tâm kiểm tra số dư khả dụng của tài khoản nguồn (phải đảm bảo số dư sau khi trừ lớn hơn hoặc bằng số dư tối thiểu duy trì tài khoản là 50.000 VNĐ). Đồng thời, đối với lệnh rút tiền mặt, hệ thống kiểm tra tồn quỹ tiền mặt thực tế trong các khay tiền của cây ATM tương ứng.')

add_p('Bước 5: Xử lý giao dịch tại Core Server và khóa đồng thời (Row-Level Lock).', bold=True, indent=False)
add_p('Nhằm giải quyết triệt để nguy cơ rút tiền trùng lặp (Race Condition) khi khách hàng thực hiện giao dịch đồng thời tại nhiều nơi, Core Server thực hiện giao dịch trong phạm vi một SqlTransaction cấp độ cô lập cao, áp dụng cơ chế khóa dòng WITH (UPDLOCK, ROWLOCK) trên bản ghi tài khoản. Hệ thống thực hiện trừ tiền tài khoản nguồn, cập nhật số dư mới, và ghi nhận nhật ký vào bảng GiaoDich.')

add_p('Bước 6: Nhả tiền mặt vật lý và cập nhật số lượng tờ tiền khay ATM.', bold=True, indent=False)
add_p('Sau khi máy chủ phản hồi giao dịch thành công (WITHDRAW_SUCCESS), máy ATM Client điều khiển cơ cấu nhả tiền mặt qua khay nhả tiền theo đúng mệnh giá tiền yêu cầu (500k, 200k, 100k, 50k), đồng thời gửi gói tin cập nhật trừ số lượng tờ tiền tồn trong khay máy ATM về Server.')

add_p('Bước 7: Trả thẻ vật lý và in biên lai nhiệt sao kê.', bold=True, indent=False)
add_p('Để phòng tránh tình trạng khách hàng đã lấy tiền nhưng bỏ quên thẻ tại cây ATM, hệ thống nhả thẻ ATM ra trước, phát âm thanh cảnh báo khách hàng rút thẻ, sau đó mới cho phép in biên lai hóa đơn nhiệt và tự động đóng phiên giao dịch, đưa màn hình trở về trạng thái chờ (Login).')

add_heading_3('1.1.3. Ưu nhược điểm của hệ thống hiện tại.')
add_p('Ưu điểm của mô hình vận hành tự động:', bold=True, indent=False)
add_bullet('Tiết kiệm tối đa chi phí nhân sự và chi phí mở rộng quầy giao dịch vật lý tại các chi nhánh.')
add_bullet('Cung cấp dịch vụ tài chính liên tục 24 giờ một ngày, 7 ngày trong tuần không phụ thuộc vào giờ hành chính.')
add_bullet('Khách hàng chủ động thao tác rút tiền và chuyển tiền nhanh chóng chỉ trong vài giây.')

add_p('Nhược điểm và các nguy cơ kỹ thuật cần giải quyết:', bold=True, indent=False)
add_bullet('Nguy cơ xung đột dữ liệu đồng thời (Race Condition): Nếu hệ thống không áp dụng cơ chế khóa luồng cơ sở dữ liệu chặt chẽ, một tài khoản có thể bị lợi dụng để rút tiền cùng một thời điểm từ hai cây ATM khác nhau vượt quá số dư thực tế.')
add_bullet('Mất kiểm soát tồn quỹ tiền mặt tại các trạm xa: Thiếu cơ chế giám sát thời gian thực khiến một số cây ATM bị cạn tiền mà bộ phận tiếp quỹ không nắm bắt kịp thời.')
add_bullet('Độ trễ và mất gói tin mạng: Trong môi trường mạng phân tán, khi trạm ATM bị đứt kết nối mạng tạm thời, nếu thiếu cơ chế nhịp tim (Heartbeat) và tự phục hồi kết nối thì trạm ATM sẽ bị treo hoặc mất đồng bộ trạng thái.')

add_heading_2('1.2. Xác lập dự án.')

add_heading_3('1.2.1. Mục tiêu của dự án mới.')
add_p('Mục tiêu tổng quát của dự án là thiết kế và xây dựng trọn vẹn một hệ thống phần mềm Desktop Application kết nối mạng phân tán Client - Server chuyên nghiệp cho Ngân hàng TMCP Điện Lực (EPU Bank). Hệ thống đảm bảo tự động hóa hoàn toàn các thao tác giao dịch tại các trạm ATM Kiosk ngoại vi, đồng thời cung cấp giao diện quản trị NOC Dashboard tập trung cho phép bộ phận vận hành theo dõi nhịp đập mạng lưới, tình trạng tiền mặt, và điều phối bảo trì kịp thời.')

add_heading_3('1.2.2. Yêu cầu hệ thống mới.')
add_p('a. Yêu cầu về phần mềm (Functional Requirements):', bold=True, indent=False)
add_bullet('Chức năng xác thực danh tính chủ thẻ qua số thẻ và mã PIN 6 số.')
add_bullet('Chức năng tự động khóa thẻ khi nhập sai mã PIN quá 3 lần liên tiếp.')
add_bullet('Chức năng vấn tin số dư tài khoản trực tuyến.')
add_bullet('Chức năng rút tiền mặt với nhiều mệnh giá định sẵn và tùy chọn mệnh giá hợp lệ.')
add_bullet('Chức năng chuyển khoản liên tài khoản 24/7 với cơ chế xác thực tên người nhận trước khi chuyển.')
add_bullet('Chức năng đổi mã PIN thẻ ATM có xác thực mật mã cũ.')
add_bullet('Chức năng truy vấn lịch sử 5 giao dịch gần nhất và trực quan hóa luồng tiền (+/-).')
add_bullet('Chức năng in biên lai nhiệt mô phỏng cuộn giấy in và cho phép xuất biên lai ra tập tin văn bản Notepad.')
add_bullet('Chức năng giám sát mạng lưới trạm ATM NOC thời gian thực (KPI thẻ, Live Log, trạng thái Online/Offline/Maintenance).')
add_bullet('Chức năng tiếp quỹ tiền mặt máy ATM từ xa.')
add_bullet('Chức năng đặt chế độ bảo trì trạm ATM từ xa.')
add_bullet('Cơ chế Heartbeat 4 giây định kỳ và tự động phục hồi kết nối trạm ATM.')

add_p('b. Yêu cầu phi chức năng (Non-Functional Requirements):', bold=True, indent=False)
add_bullet('Tính bảo mật và toàn vẹn dữ liệu: Mã hóa mã PIN lưu trữ, khóa dòng dữ liệu Row-Level Lock khi cập nhật số dư, cô lập giao dịch SqlTransaction đảm bảo tính chất ACID (Atomicity, Consistency, Isolation, Durability).')
add_bullet('Hiệu năng xử lý: Thời gian đáp ứng một giao dịch Socket không quá 1.5 giây trong điều kiện mạng nội bộ.')
add_bullet('Tính sẵn sàng: Hệ thống duy trì hoạt động 24/7, máy chủ trung tâm có khả năng xử lý đồng thời hàng chục kết nối Socket TCP độc lập không nghẽn luồng.')
add_bullet('Môi trường và công nghệ phát triển: Ngôn ngữ lập trình C# trên nền tảng .NET Framework 8.0/Windows Forms, hệ quản trị cơ sở dữ liệu Microsoft SQL Server 2022.')

add_heading_3('1.2.3. Phạm vi thực hiện dự án.')
add_p('Dự án tập trung triển khai và đánh giá hoạt động trên mô hình phân tán gồm 3 phân hệ chính:')
add_bullet('Phân hệ Bank.Common: Chứa các cấu trúc truyền thông DTO (Data Transfer Object), mã giao thức Socket và thư viện kết nối cơ sở dữ liệu chung DatabaseHelper.')
add_bullet('Phân hệ Bank.Server: Máy chủ điều hành trung tâm, lắng nghe Socket TCP Port 8888, quản lý đa luồng kết nối máy khách ClientHandler, định thời Watchdog giám sát Heartbeat và giao diện NOC Dashboard.')
add_bullet('Phân hệ Bank.Client: Ứng dụng mô phỏng cây ATM Kiosk hoàn chỉnh, tích hợp bàn phím ảo PINPad, khe nhận thẻ, khay tiền mặt và máy in biên lai nhiệt.')

add_heading_3('1.2.4. Ước tính chi phí đầu tư.')
add_p('Dự toán kinh phí nghiên cứu và triển khai dự án cho một cụm mạng lưới thí điểm ban đầu gồm 1 máy chủ trung tâm và 3 cây ATM Kiosk được tổng hợp trong Bảng 1.2.4 dưới đây:')

add_table_caption('Bảng 1.2.4: Bảng ước tính chi phí đầu tư phát triển hệ thống')

tbl_cost = doc.add_table(rows=5, cols=4)
tbl_cost.alignment = WD_TABLE_ALIGNMENT.CENTER
tbl_cost.autofit = False

headers_c = ['STT', 'Hạng mục đầu tư', 'Nội dung chi tiết', 'Dự toán kinh phí (VNĐ)']
widths_c = [Inches(0.6), Inches(2.2), Inches(2.3), Inches(1.5)]

for c_idx, (h, w) in enumerate(zip(headers_c, widths_c)):
    cell = tbl_cost.cell(0, c_idx)
    cell.width = w
    cell.text = h
    set_cell_border(cell)
    set_cell_shading(cell, "E2E8F0")
    set_cell_margins(cell, top=100, bottom=100, left=100, right=100)
    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.runs[0].font.name = 'Times New Roman'
    p.runs[0].font.size = Pt(11)
    p.runs[0].font.bold = True

cost_rows = [
    ("1", "Trang thiết bị phần cứng", "Hệ thống máy chủ Core Server, màn hình cảm ứng Kiosk ATM, UPS lưu điện dự phòng và phụ kiện kết nối mạng.", "50.000.000"),
    ("2", "Phát triển phần mềm", "Chi phí nghiên cứu, thiết kế cơ sở dữ liệu, lập trình Socket TCP, thiết kế giao diện WinForms và kiểm thử phần mềm.", "80.000.000"),
    ("3", "Bảo trì và vận hành năm đầu", "Chi phí giám sát định kỳ, bản quyền hệ quản trị CSDL, đường truyền Internet chuyên dụng và hỗ trợ kỹ thuật 24/7.", "20.000.000"),
    ("TỔNG CỘNG", "", "Toàn bộ kinh phí giai đoạn 1 của dự án", "150.000.000")
]

for r_idx, (stt, hm, nd, cp) in enumerate(cost_rows, start=1):
    for c_idx, val in enumerate([stt, hm, nd, cp]):
        cell = tbl_cost.cell(r_idx, c_idx)
        cell.width = widths_c[c_idx]
        cell.text = val
        set_cell_border(cell)
        set_cell_margins(cell, top=80, bottom=80, left=100, right=100)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER if c_idx in [0, 3] else WD_ALIGN_PARAGRAPH.LEFT
        for run in p.runs:
            run.font.name = 'Times New Roman'
            run.font.size = Pt(11)
            if r_idx == 4:
                run.font.bold = True

p_sp = doc.add_paragraph()
p_sp.paragraph_format.space_after = Pt(8)

doc.add_page_break()

# =============================================================
# CHƯƠNG 2: PHÂN TÍCH THIẾT KẾ HỆ THỐNG
# =============================================================
add_heading_1('CHƯƠNG 2: PHÂN TÍCH THIẾT KẾ HỆ THỐNG')

add_heading_2('2.1. Xác định các Actor và Usecase tổng quát của hệ thống.')
add_heading_3('2.1.1. Actor và Usecase tổng quát.')
add_p('Hệ thống giao dịch ngân hàng và quản lý mạng lưới ATM phân tán bao gồm 3 tác nhân chính tương tác với hệ thống: Khách (Guest), Khách hàng chính thức (Customer), và Quản trị viên trung tâm điều hành (Admin/NOC). Bảng 2.1.1 mô tả chi tiết quyền hạn và danh sách usecase của từng tác nhân:')

add_table_caption('Bảng 2.1.1: Bảng tổng hợp các Actor và Usecase tổng quát của hệ thống')

tbl_actor = doc.add_table(rows=4, cols=3)
tbl_actor.alignment = WD_TABLE_ALIGNMENT.CENTER
tbl_actor.autofit = False

headers_a = ['STT', 'Tác nhân (Actor)', 'Danh sách Use case tương tác']
widths_a = [Inches(0.6), Inches(2.2), Inches(3.8)]

for c_idx, (h, w) in enumerate(zip(headers_a, widths_a)):
    cell = tbl_actor.cell(0, c_idx)
    cell.width = w
    cell.text = h
    set_cell_border(cell)
    set_cell_shading(cell, "E2E8F0")
    set_cell_margins(cell, top=100, bottom=100, left=100, right=100)
    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.runs[0].font.name = 'Times New Roman'
    p.runs[0].font.size = Pt(11)
    p.runs[0].font.bold = True

actors_data = [
    ("1", "Khách (Guest)", "• Đưa thẻ ATM vào máy Kiosk\n• Đăng nhập thẻ & xác thực mã PIN"),
    ("2", "Khách hàng (Customer)", "• Vấn tin số dư tài khoản trực tuyến\n• Rút tiền mặt tại khay tiền ATM\n• Chuyển khoản liên tài khoản 24/7\n• Đổi mã bí mật PIN thẻ ATM\n• Truy vấn lịch sử 5 giao dịch gần nhất\n• In biên lai in nhiệt & xuất file Notepad"),
    ("3", "Quản trị viên mạng lưới (Admin/NOC)", "• Giám sát trung tâm trạm ATM thời gian thực\n• Đặt chế độ bảo trì trạm ATM từ xa\n• Tiếp quỹ tiền mặt máy ATM\n• Theo dõi nhịp tim Heartbeat & Watchdog\n• Khóa/Mở khóa thẻ người dùng")
]

for r_idx, (stt, act, ucs) in enumerate(actors_data, start=1):
    for c_idx, val in enumerate([stt, act, ucs]):
        cell = tbl_actor.cell(r_idx, c_idx)
        cell.width = widths_a[c_idx]
        cell.text = val
        set_cell_border(cell)
        set_cell_margins(cell, top=80, bottom=80, left=100, right=100)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER if c_idx == 0 else WD_ALIGN_PARAGRAPH.LEFT
        for run in p.runs:
            run.font.name = 'Times New Roman'
            run.font.size = Pt(11)

p_sp2 = doc.add_paragraph()
p_sp2.paragraph_format.space_after = Pt(6)

add_figure(os.path.join(DIAGRAMS_DIR, "hinh_2_1_1_uc_tong_quat.png"), "Hình 2.1.1: Biểu đồ Use case tổng quát của toàn hệ thống", width=Inches(5.8))

add_heading_2('2.2. Phân tích, thiết kế chi tiết từng chức năng của hệ thống.')

# --- 2.2.1. ĐĂNG NHẬP ---
add_heading_3('2.2.1. Chức năng Đăng nhập thẻ ATM & xác thực mã PIN.')
add_p('Chức năng Đăng nhập là cửa ngõ an ninh quan trọng nhất của trạm ATM, đảm bảo chỉ chủ sở hữu hợp pháp của chiếc thẻ mới có quyền truy cập vào nguồn tiền trong tài khoản.')

add_figure(os.path.join(DIAGRAMS_DIR, "hinh_2_2_1_uc_login.png"), "Hình 2.2.1: Biểu đồ Use case chức năng Đăng nhập", width=Inches(4.5))

add_usecase_spec_table(
    caption="Bảng 2.2.1: Đặc tả Use Case Đăng nhập thẻ ATM & xác thực mã PIN",
    uc_id="UC-01",
    uc_name="Đăng nhập thẻ ATM & xác thực mã PIN",
    actor="Khách / Chủ thẻ ATM",
    trigger="Khách hàng đưa thẻ ATM vào khe cắm thẻ và nhập mã PIN",
    pre_cond="Cây ATM ở trạng thái sẵn sàng (Online), máy chủ Core Server đang hoạt động.",
    main_flow_steps=[
        "Khách hàng đưa thẻ ATM vào khe cắm thẻ vật lý của máy Kiosk.",
        "Màn hình hiển thị giao diện nhập mã bí mật PIN 6 số và bàn phím ảo PINPad.",
        "Khách hàng nhập 6 ký tự số mã PIN và bấm nút 'Đăng nhập' (hoặc Enter).",
        "Client đóng gói thông điệp Socket: LOGIN|<SoThe>|<MaPIN> gửi về Server.",
        "Server tiếp nhận gói tin, truy vấn bảng TheATM qua phương thức KiemTraDangNhap().",
        "Server xác thực: Số thẻ tồn tại, thẻ chưa bị khóa (IsLocked = 0) và mã PIN khớp với cơ sở dữ liệu.",
        "Server hoàn nguyên số lần sai PIN (SoLanSaiPIN = 0) và trả về thông điệp LOGIN_SUCCESS|<HoTen>|<SoDu>.",
        "Client nhận phản hồi, phát âm thanh chào mừng, lưu thông tin phiên và chuyển sang Màn hình Menu chính."
    ],
    alt_flow_steps=[
        "A1: Số thẻ không tồn tại trên hệ thống -> Server trả về LOGIN_FAIL|Thẻ không hợp lệ.",
        "A2: Thẻ đang bị khóa -> Server trả về LOGIN_FAIL|Thẻ của quý khách đã bị khóa, vui lòng liên hệ quầy giao dịch.",
        "A3: Mã PIN không chính xác -> Server tăng biến SoLanSaiPIN thêm 1 và trả về cảnh báo số lần thử còn lại.",
        "A4: Nhập sai mã PIN 3 lần liên tiếp -> Kích hoạt Use case Khóa thẻ tự động (UC-12)."
    ],
    post_cond="Phiên làm việc của khách hàng được khởi tạo thành công trên ATM Client."
)

add_figure(os.path.join(DIAGRAMS_DIR, "hinh_2_2_2_seq_login.png"), "Hình 2.2.2: Biểu đồ trình tự chức năng Đăng nhập thẻ & xác thực PIN", width=Inches(5.5))

# --- 2.2.2. VẤN TIN SỐ DƯ ---
add_heading_3('2.2.2. Chức năng Vấn tin số dư tài khoản.')
add_p('Chức năng Vấn tin số dư cho phép khách hàng kiểm tra chính xác số dư khả dụng và số dư thực tế của tài khoản ngân hàng ngay trên màn hình cảm ứng ATM.')

add_figure(os.path.join(DIAGRAMS_DIR, "hinh_2_2_3_uc_sodu.png"), "Hình 2.2.3: Biểu đồ Use case chức năng Vấn tin số dư", width=Inches(4.5))

add_usecase_spec_table(
    caption="Bảng 2.2.2: Đặc tả Use Case Vấn tin số dư tài khoản",
    uc_id="UC-02",
    uc_name="Vấn tin số dư tài khoản",
    actor="Khách hàng đã đăng nhập",
    trigger="Khách hàng bấm chọn chức năng 'Vấn tin số dư' trên Menu chính",
    pre_cond="Khách hàng đã đăng nhập thành công vào hệ thống ATM.",
    main_flow_steps=[
        "Khách hàng bấm chọn nút 'Vấn tin số dư' trên Màn hình Menu chính.",
        "Client lấy số tài khoản hiện tại từ phiên đăng nhập và gửi gói tin CHECK_BALANCE|<SoTaiKhoan>.",
        "Server đọc thông tin số dư mới nhất từ bảng TaiKhoan qua phương thức LayThongTinTaiKhoan().",
        "Server gửi gói tin phản hồi BALANCE_INFO|<SoDu> về cho máy ATM Client.",
        "Màn hình Menu chính hiển thị số dư trực quan định dạng tiền tệ Việt Nam (VNĐ) kèm hiệu ứng ẩn/hiện số dư."
    ],
    alt_flow_steps=[
        "A1: Mất kết nối Socket tới Server -> Client hiển thị thông báo lỗi mạng và giữ nguyên số dư tạm trong cache phiên."
    ],
    post_cond="Khách hàng nắm được thông tin số dư tài chính hiện tại của mình."
)

add_figure(os.path.join(DIAGRAMS_DIR, "hinh_2_2_4_seq_sodu.png"), "Hình 2.2.4: Biểu đồ trình tự chức năng Vấn tin số dư", width=Inches(5.5))

# --- 2.2.3. RÚT TIỀN MẶT ---
add_heading_3('2.2.3. Chức năng Rút tiền mặt tại ATM (Row-Level Lock).')
add_p('Chức năng Rút tiền mặt là nghiệp vụ cốt lõi của máy ATM. Hệ thống cài đặt thuật toán kiểm tra tồn quỹ khay tiền và cơ chế khóa dòng dữ liệu Row-Level Lock để giải quyết triệt để bài toán rút tiền trùng lặp (Race Condition).')

add_figure(os.path.join(DIAGRAMS_DIR, "hinh_2_2_5_uc_ruttien.png"), "Hình 2.2.5: Biểu đồ Use case chức năng Rút tiền mặt tại ATM", width=Inches(4.5))

add_usecase_spec_table(
    caption="Bảng 2.2.3: Đặc tả Use Case Rút tiền mặt tại ATM",
    uc_id="UC-03",
    uc_name="Rút tiền mặt tại ATM",
    actor="Khách hàng",
    trigger="Khách hàng chọn chức năng Rút tiền và chọn mệnh giá tiền",
    pre_cond="Khách hàng đã đăng nhập, số dư tài khoản >= số tiền rút + 50.000 VNĐ, khay ATM còn tiền.",
    main_flow_steps=[
        "Khách hàng bấm chọn phím mệnh giá định sẵn (100k, 200k, 500k, 1tr, 2tr) hoặc nhập số tiền khác là bội số của 50.000 VNĐ.",
        "Client gửi yêu cầu rút tiền: WITHDRAW|<SoTaiKhoan>|<SoTien>|<MaATM> qua Socket TCP.",
        "Server khởi tạo SqlTransaction và kích hoạt truy vấn khóa dòng: SELECT SoDu FROM TaiKhoan WITH (UPDLOCK, ROWLOCK) WHERE SoTaiKhoan = @acc.",
        "Server kiểm tra số dư: nếu số dư thỏa mãn, kiểm tra tồn quỹ tiền mặt của máy ATM trong bảng MayATM.",
        "Server thực hiện trừ số dư tài khoản, trừ tiền mặt tại trạm ATM, ghi nhật ký vào bảng GiaoDich và Commit Transaction.",
        "Server trả về gói tin WITHDRAW_SUCCESS|<SoDuMoi>.",
        "Client kích hoạt động cơ khay tiền (Cash Dispenser), nhả tiền mặt vật lý ra khe tiền và phát âm thanh.",
        "Màn hình hiển thị câu hỏi: 'Quý khách có muốn in biên lai giao dịch không?'."
    ],
    alt_flow_steps=[
        "A1: Số dư tài khoản không đủ -> Server Rollback Transaction và trả về WITHDRAW_FAIL|Số dư không đủ.",
        "A2: Máy ATM hết tiền mặt trong khay -> Server trả về WITHDRAW_FAIL|Máy ATM tạm thời hết tiền mệnh giá này.",
        "A3: Số tiền rút vượt hạn mức giao dịch một lần (5.000.000 VNĐ) -> Client báo lỗi ngay trên giao diện."
    ],
    post_cond="Tiền mặt được nhả ra khỏi khay, tài khoản bị trừ tiền, nhật ký giao dịch được lưu vết vĩnh viễn."
)

add_figure(os.path.join(DIAGRAMS_DIR, "hinh_2_2_6_seq_ruttien.png"), "Hình 2.2.6: Biểu đồ trình tự chức năng Rút tiền mặt (Row-Level Locking)", width=Inches(5.5))

# --- 2.2.4. CHUYỂN KHOẢN ---
add_heading_3('2.2.4. Chức năng Chuyển khoản liên tài khoản 24/7.')
add_p('Chức năng Chuyển khoản 24/7 cho phép chủ thẻ điều chuyển vốn sang tài khoản khác trong cùng hệ thống ngân hàng EPU Bank tức thì, áp dụng kỹ thuật xác thực danh tính người nhận hai bước.')

add_figure(os.path.join(DIAGRAMS_DIR, "hinh_2_2_7_uc_chuyenkhoan.png"), "Hình 2.2.7: Biểu đồ Use case chức năng Chuyển khoản liên tài khoản", width=Inches(4.5))

add_usecase_spec_table(
    caption="Bảng 2.2.4: Đặc tả Use Case Chuyển khoản liên tài khoản 24/7",
    uc_id="UC-04",
    uc_name="Chuyển khoản liên tài khoản 24/7",
    actor="Khách hàng",
    trigger="Khách hàng chọn chức năng Chuyển khoản trên màn hình",
    pre_cond="Khách hàng đã đăng nhập, tài khoản đích tồn tại và đang hoạt động.",
    main_flow_steps=[
        "Khách hàng nhập số tài khoản người nhận (vd: 1002) vào ô nhập liệu.",
        "Client tự động gửi lệnh CHECK_RECEIVER|<SoTaiKhoanNhan> qua Socket.",
        "Server truy vấn bảng TaiKhoan và KhachHang, trả về họ tên chủ tài khoản nhận (vd: TRẦN THỊ BÌNH).",
        "Client hiển thị họ tên người nhận lên giao diện để khách hàng kiểm tra đối chiếu.",
        "Khách hàng nhập số tiền cần chuyển và nội dung chuyển tiền, bấm 'Xác nhận chuyển khoản'.",
        "Client gửi lệnh TRANSFER|<TKGui>|<TKNhan>|<SoTien>|<NoiDung>.",
        "Server mở SqlTransaction kép (Atomic Transaction): Trừ tiền tài khoản nguồn, Cộng tiền tài khoản thụ hưởng, ghi 2 dòng biến động số dư và ghi bảng ChiTietChuyenKhoan.",
        "Server Commit Transaction và phản hồi TRANSFER_SUCCESS|<SoDuMoi>.",
        "Client hiển thị màn hình chúc mừng chuyển khoản thành công."
    ],
    alt_flow_steps=[
        "A1: Số tài khoản thụ hưởng trùng với tài khoản người gửi -> Báo lỗi: Không thể tự chuyển khoản cho chính mình.",
        "A2: Tài khoản thụ hưởng không tồn tại -> Báo lỗi: Số tài khoản người nhận không tồn tại.",
        "A3: Số dư tài khoản người gửi không đủ -> Báo lỗi: Số dư khả dụng không đủ để thực hiện giao dịch."
    ],
    post_cond="Tài khoản gửi bị trừ tiền, tài khoản nhận nhận được tiền tức thì, giao dịch ghi nhận vào CSDL."
)

add_figure(os.path.join(DIAGRAMS_DIR, "hinh_2_2_8_seq_chuyenkhoan.png"), "Hình 2.2.8: Biểu đồ trình tự chức năng Chuyển khoản (SqlTransaction kép)", width=Inches(5.5))

# --- 2.2.5. ĐỔI MÃ PIN ---
add_heading_3('2.2.5. Chức năng Đổi mã PIN thẻ ATM.')
add_p('Đổi mã PIN là tính năng bảo vệ an toàn tài khoản bắt buộc được khuyến nghị thực hiện định kỳ hoặc trong lần đầu tiên khách hàng kích hoạt thẻ.')

add_figure(os.path.join(DIAGRAMS_DIR, "hinh_2_2_9_uc_doipin.png"), "Hình 2.2.9: Biểu đồ Use case chức năng Đổi mã PIN thẻ ATM", width=Inches(4.5))

add_usecase_spec_table(
    caption="Bảng 2.2.5: Đặc tả Use Case Đổi mã PIN thẻ ATM",
    uc_id="UC-05",
    uc_name="Đổi mã PIN thẻ ATM",
    actor="Khách hàng",
    trigger="Khách hàng bấm chọn tính năng 'Đổi mã PIN' trên Menu",
    pre_cond="Khách hàng đã đăng nhập bằng thẻ ATM hợp lệ.",
    main_flow_steps=[
        "Khách hàng nhập mã PIN hiện tại (mã PIN cũ).",
        "Khách hàng nhập mã PIN mới (6 chữ số) và nhập lại mã PIN mới lần 2 để xác nhận.",
        "Client kiểm tra biểu thức chính quy Regex: mã PIN mới phải đủ 6 ký tự số, không được trùng mã PIN cũ, và 2 ô mã PIN mới phải khớp nhau.",
        "Client gửi gói tin: CHANGE_PIN|<SoThe>|<PinCu>|<PinMoi>.",
        "Server đối chiếu mã PIN cũ trong bảng TheATM, cập nhật trường MaPIN = @PinMoi.",
        "Server trả về CHANGE_PIN_SUCCESS.",
        "Client thông báo đổi mã PIN thành công và tự động đăng xuất để khách hàng đăng nhập lại bằng mã PIN mới."
    ],
    alt_flow_steps=[
        "A1: Mã PIN cũ không chính xác -> Server trả về thông báo lỗi mã PIN hiện tại không đúng.",
        "A2: Mã PIN mới trùng khớp với mã PIN cũ -> Báo lỗi: Mã PIN mới không được trùng mã PIN hiện tại.",
        "A3: Hai lần nhập mã PIN mới không khớp -> Client báo lỗi ngay trước khi gửi gói tin."
    ],
    post_cond="Mã PIN mới được cập nhật vào cơ sở dữ liệu thẻ của ngân hàng."
)

add_figure(os.path.join(DIAGRAMS_DIR, "hinh_2_2_10_seq_doipin.png"), "Hình 2.2.10: Biểu đồ trình tự chức năng Đổi mã PIN thẻ ATM", width=Inches(5.5))

# --- 2.2.6. LỊCH SỬ GIAO DỊCH ---
add_heading_3('2.2.6. Chức năng Truy vấn lịch sử giao dịch.')
add_p('Chức năng Lịch sử giao dịch cung cấp bảng kê chi tiết các giao dịch biến động gần nhất của tài khoản, giúp khách hàng dễ dàng quản lý chi tiêu.')

add_figure(os.path.join(DIAGRAMS_DIR, "hinh_2_2_11_uc_history.png"), "Hình 2.2.11: Biểu đồ Use case chức năng Truy vấn lịch sử giao dịch", width=Inches(4.5))

add_usecase_spec_table(
    caption="Bảng 2.2.6: Đặc tả Use Case Truy vấn lịch sử giao dịch",
    uc_id="UC-06",
    uc_name="Truy vấn lịch sử giao dịch",
    actor="Khách hàng",
    trigger="Khách hàng chọn chức năng 'Lịch sử giao dịch'",
    pre_cond="Khách hàng đã đăng nhập tài khoản.",
    main_flow_steps=[
        "Khách hàng bấm chọn phím 'Lịch sử giao dịch' trên Menu chính.",
        "Client gửi gói tin GET_HISTORY|<SoTaiKhoan> về cho Server.",
        "Server thực hiện truy vấn SQL: SELECT TOP 5 * FROM GiaoDich WHERE SoTaiKhoan = @acc ORDER BY ThoiGian DESC.",
        "Server đóng gói danh sách TransactionDTO thành chuỗi dữ liệu phân tách và gửi về Client.",
        "Client phân tích chuỗi, nạp dữ liệu lên lưới DataGridView với màu sắc trực quan (màu xanh cho tiền vào, màu đỏ cho tiền ra).",
        "Khách hàng xem chi tiết ngày giờ, loại giao dịch, số tiền và số dư sau giao dịch."
    ],
    alt_flow_steps=[
        "A1: Tài khoản chưa có giao dịch phát sinh -> Hiển thị thông báo: Quý khách chưa có giao dịch nào gần đây."
    ],
    post_cond="Dữ liệu sao kê 5 giao dịch gần nhất được hiển thị đầy đủ trên màn hình."
)

add_figure(os.path.join(DIAGRAMS_DIR, "hinh_2_2_12_seq_history.png"), "Hình 2.2.12: Biểu đồ trình tự chức năng Truy vấn lịch sử giao dịch", width=Inches(5.5))

# --- 2.2.7. IN BIÊN LAI ---
add_heading_3('2.2.7. Chức năng In và xuất biên lai in nhiệt.')
add_p('Hệ thống tích hợp mô-đun in biên lai nhiệt điện tử, hiển thị mẫu hóa đơn chân thực có mã vạch barcode và cho phép xuất biên lai ra ứng dụng Notepad trên hệ điều hành.')

add_figure(os.path.join(DIAGRAMS_DIR, "hinh_2_2_13_uc_receipt.png"), "Hình 2.2.7: Biểu đồ Use case chức năng In và xuất biên lai in nhiệt", width=Inches(4.5))

add_usecase_spec_table(
    caption="Bảng 2.2.7: Đặc tả Use Case In và xuất biên lai in nhiệt",
    uc_id="UC-07",
    uc_name="In và xuất biên lai in nhiệt",
    actor="Khách hàng",
    trigger="Khách hàng chọn 'In biên lai' sau khi giao dịch hoặc tại màn hình sao kê",
    pre_cond="Giao dịch tài chính (rút tiền/chuyển khoản) đã hoàn thành hoặc đang xem lịch sử.",
    main_flow_steps=[
        "Khách hàng bấm phím 'In biên lai' trên màn hình.",
        "Hệ thống mở cửa sổ FormReceipt hiển thị mô phỏng cuộn giấy in nhiệt với đầy đủ thông tin: Logo ngân hàng, Mã giao dịch, Cây ATM, Thời gian, Số tiền, Số dư và Mã vạch.",
        "Khách hàng bấm nút 'In ra file Text (Notepad)'.",
        "Hệ thống sử dụng lớp File.WriteAllText() để tạo tập tin BienLai_<MaGD>.txt trên thư mục máy tính.",
        "Hệ thống gọi Process.Start('notepad.exe', path) để tự động bật cửa sổ Notepad chứa toàn bộ nội dung hóa đơn."
    ],
    alt_flow_steps=[
        "A1: Khách hàng không muốn in hóa đơn -> Bấm nút 'Không' / 'Đóng' để kết thúc giao dịch nhanh chóng."
    ],
    post_cond="Tập tin biên lai văn bản được ghi lưu thành công trên ổ cứng và hiển thị trước mắt người dùng."
)

add_figure(os.path.join(DIAGRAMS_DIR, "hinh_2_2_14_seq_receipt.png"), "Hình 2.2.8: Biểu đồ trình tự chức năng In và xuất biên lai ra Notepad", width=Inches(5.5))

# --- 2.2.8. GIÁM SÁT TRUNG TÂM NOC ---
add_heading_3('2.2.8. Chức năng Giám sát trung tâm mạng lưới trạm ATM (NOC Dashboard).')
add_p('Trung tâm điều hành mạng lưới (NOC Dashboard) là công cụ kiểm soát toàn diện dành riêng cho ban quản trị ngân hàng, hiển thị các chỉ số KPI thời gian thực và nhật ký sự kiện trực tiếp (Live Event Log).')

add_figure(os.path.join(DIAGRAMS_DIR, "hinh_2_2_15_uc_noc.png"), "Hình 2.2.9: Biểu đồ Use case chức năng Giám sát trung tâm mạng lưới ATM NOC", width=Inches(4.5))

add_usecase_spec_table(
    caption="Bảng 2.2.8: Đặc tả Use Case Giám sát trung tâm mạng lưới trạm ATM NOC",
    uc_id="UC-08",
    uc_name="Giám sát trung tâm mạng lưới trạm ATM NOC",
    actor="Quản trị viên mạng lưới (Admin)",
    trigger="Quản trị viên khởi chạy ứng dụng Bank.Server",
    pre_cond="Hạ tầng mạng nội bộ hoạt động, cơ sở dữ liệu SQL Server đã sẵn sàng kết nối.",
    main_flow_steps=[
        "Quản trị viên khởi chạy máy chủ Bank.Server, form FormServerDashboard xuất hiện.",
        "Máy chủ tự động mở cổng lắng nghe Socket TCP Port 8888 trên tất cả địa chỉ IP khả dụng.",
        "Hệ thống tải danh sách toàn bộ các cây ATM từ cơ sở dữ liệu lên bảng điều khiển.",
        "4 thẻ KPI tự động tính toán và hiển thị: Tổng số cây ATM, Số trạm Online, Số trạm Offline, và Tổng quỹ tiền mặt toàn hệ thống.",
        "Bật Timer Watchdog chạy ngầm chu kỳ 3 giây để kiểm tra tuổi thọ Heartbeat của các máy khách.",
        "Khung Live Event Log liên tục ghi nhận các gói tin kết nối, giao dịch rút tiền, nạp tiền và trạng thái nhịp tim."
    ],
    alt_flow_steps=[
        "A1: Cổng Socket 8888 bị chiếm dụng bởi ứng dụng khác -> Hiển thị cảnh báo lỗi cổng và yêu cầu đổi cổng lắng nghe."
    ],
    post_cond="Máy chủ ở trạng thái lắng nghe liên tục và phản ánh chính xác tình trạng mạng lưới."
)

add_figure(os.path.join(DIAGRAMS_DIR, "hinh_2_2_16_seq_noc.png"), "Hình 2.2.10: Biểu đồ trình tự chức năng Giám sát trung tâm trạm ATM NOC", width=Inches(5.5))

# --- 2.2.9. BẢO TRÌ TỪ XA ---
add_heading_3('2.2.9. Chức năng Đặt chế độ bảo trì trạm ATM từ xa.')
add_p('Khi một trạm ATM gặp sự cố phần cứng khay tiền hoặc cần bảo dưỡng kỹ thuật, quản trị viên có thể kích hoạt chế độ bảo trì từ xa ngay trên Server NOC mà không cần đến tận nơi.')

add_figure(os.path.join(DIAGRAMS_DIR, "hinh_2_2_17_uc_baotri.png"), "Hình 2.2.11: Biểu đồ Use case chức năng Đặt chế độ bảo trì trạm ATM từ xa", width=Inches(4.5))

add_usecase_spec_table(
    caption="Bảng 2.2.9: Đặc tả Use Case Đặt chế độ bảo trì trạm ATM từ xa",
    uc_id="UC-09",
    uc_name="Đặt chế độ bảo trì trạm ATM từ xa",
    actor="Quản trị viên (Admin)",
    trigger="Quản trị viên bấm nút 'Đặt chế độ Bảo trì' trên Dashboard",
    pre_cond="Cây ATM mục tiêu đang kết nối hoặc có trong danh sách quản lý của máy chủ.",
    main_flow_steps=[
        "Quản trị viên bấm nút 'Đặt chế độ Bảo trì' trên thanh điều khiển NOC.",
        "Cửa sổ Popup xuất hiện cho phép lựa chọn trạm ATM (ví dụ: ATM03) và nhập lý do bảo trì.",
        "Quản trị viên bấm nút 'Xác nhận Đặt bảo trì'.",
        "Server cập nhật trạng thái trạm trong bộ nhớ và cơ sở dữ liệu thành 'Bảo trì' (Maintenance).",
        "Server gửi gói tin SET_MAINTENANCE về cho trạm ATM tương ứng.",
        "Trạm ATM Client nhận lệnh, lập tức khóa màn hình đăng nhập, chuyển màu đèn trạng thái sang màu Cam và hiển thị thông báo: 'Máy ATM đang tạm thời bảo trì'.",
        "Dashboard ghi nhận sự kiện vào khung Live Event Log và cập nhật giảm số trạm Online."
    ],
    alt_flow_steps=[
        "A1: Hủy chế độ bảo trì -> Quản trị viên bấm 'Mở lại hoạt động', máy chủ gửi lệnh khôi phục trạng thái Online cho trạm ATM."
    ],
    post_cond="Trạm ATM bị tạm ngưng giao dịch để đảm bảo an toàn cho khách hàng."
)

add_figure(os.path.join(DIAGRAMS_DIR, "hinh_2_2_18_seq_baotri.png"), "Hình 2.2.12: Biểu đồ trình tự chức năng Đặt chế độ bảo trì ATM từ xa", width=Inches(5.5))

# --- 2.2.10. TIẾP QUỸ TIỀN MẶT ---
add_heading_3('2.2.10. Chức năng Nạp quỹ tiền mặt ATM (Tiếp quỹ máy ATM).')
add_p('Tiếp quỹ là nghiệp vụ nạp thêm tiền mặt vào các khay tiền của cây ATM khi lượng tồn quỹ xuống dưới ngưỡng an toàn, đảm bảo máy ATM không bị gián đoạn hoạt động rút tiền.')

add_figure(os.path.join(DIAGRAMS_DIR, "hinh_2_2_19_uc_tiepquy.png"), "Hình 2.2.13: Biểu đồ Use case chức năng Tiếp quỹ tiền mặt ATM", width=Inches(4.5))

add_usecase_spec_table(
    caption="Bảng 2.2.10: Đặc tả Use Case Nạp quỹ tiền mặt ATM (Tiếp quỹ)",
    uc_id="UC-10",
    uc_name="Nạp quỹ tiền mặt ATM (Tiếp quỹ máy ATM)",
    actor="Quản trị viên tiếp quỹ / Kỹ thuật viên",
    trigger="Quản trị viên bấm nút 'Nạp quỹ tiền mặt' trên Server Dashboard",
    pre_cond="Máy chủ đang hoạt động, đã xác định được cây ATM cần tiếp quỹ.",
    main_flow_steps=[
        "Quản trị viên bấm chọn cây ATM trên bảng điều khiển và nhấn nút 'Nạp quỹ tiền mặt'.",
        "Hộp thoại tiếp quỹ mở ra, cho phép chọn các gói tiếp quỹ định sẵn (+50 triệu, +100 triệu, +200 triệu) hoặc nhập số tiền tùy chọn.",
        "Quản trị viên bấm nút 'Xác nhận Nạp tiền'.",
        "Server gọi phương thức DatabaseHelper.CapNhatTienMatMayATM(maAtm, soTienNap).",
        "Cơ sở dữ liệu thực hiện câu lệnh UPDATE MayATM SET TongTienMat = TongTienMat + @soTienNap.",
        "Server gửi bản tin thông báo số dư quỹ mới cho trạm ATM Client để đồng bộ khay tiền.",
        "Thẻ KPI 'Tổng quỹ tiền mặt' trên Server Dashboard tự động cộng dồn số tiền mới nạp.",
        "Ghi nhật ký sự kiện tiếp quỹ vào Live Event Log."
    ],
    alt_flow_steps=[
        "A1: Số tiền nạp không hợp lệ (nhỏ hơn 0) -> Hệ thống báo lỗi và yêu cầu nhập lại số tiền hợp lệ."
    ],
    post_cond="Lượng tiền mặt tại cây ATM được gia tăng và đồng bộ trên toàn mạng lưới."
)

add_figure(os.path.join(DIAGRAMS_DIR, "hinh_2_2_20_seq_tiepquy.png"), "Hình 2.2.14: Biểu đồ trình tự chức năng Nạp quỹ tiền mặt ATM", width=Inches(5.5))

# --- 2.2.11. HEARTBEAT & PHỤC HỒI MẠNG ---
add_heading_3('2.2.11. Chức năng Heartbeat & Tự phục hồi kết nối.')
add_p('Cơ chế Heartbeat (Nhịp tim mạng) và Watchdog Timer là xương sống đảm bảo tính tự động hóa và độ tin cậy của mạng lưới ATM phân tán trong môi trường truyền thông không ổn định.')

add_figure(os.path.join(DIAGRAMS_DIR, "hinh_2_2_21_uc_heartbeat.png"), "Hình 2.2.15: Biểu đồ Use case chức năng Heartbeat & Tự phục hồi kết nối", width=Inches(4.5))

add_usecase_spec_table(
    caption="Bảng 2.2.11: Đặc tả Use Case Heartbeat & Tự phục hồi kết nối",
    uc_id="UC-11",
    uc_name="Heartbeat & Tự phục hồi kết nối mạng phân tán",
    actor="Hệ thống mạng tự động (ATM Client & Bank Server)",
    trigger="Timer 4 giây tại Client và Timer Watchdog 3 giây tại Server tự động kích hoạt",
    pre_cond="Trạm ATM Client và Core Server đang khởi chạy.",
    main_flow_steps=[
        "Cứ mỗi 4 giây, tiến trình ngầm tại ATM Client tự động gửi bản tin Socket: HEARTBEAT|<MaATM> về Server.",
        "Server tiếp nhận gói tin, cập nhật thời điểm nhận tin LastHeartbeat = DateTime.Now của trạm tương ứng.",
        "Nếu trạm ATM đó trước đó đang ở trạng thái 'Offline', Server tự động kích hoạt tiến trình tự phục hồi, chuyển trạng thái sang 'Online'.",
        "Server ghi nhận sự kiện đặc biệt: '[TỰ PHỤC HỒI KẾT NỐI] Cây <MaATM> đã online trở lại' lên Live Event Log.",
        "Server phản hồi bản tin HEARTBEAT_ACK về cho Client.",
        "Tại Server, Timer Watchdog định kỳ mỗi 3 giây rà soát tất cả các trạm: nếu trạm nào có (Now - LastHeartbeat) > 10 giây thì tự động chuyển trạng thái trạm đó thành 'Offline' và cập nhật thẻ KPI."
    ],
    alt_flow_steps=[
        "A1: Đứt cáp mạng vật lý -> Client không thể gửi gói tin, Watchdog phát hiện quá hạn 10s và gắn cờ Offline trên Dashboard."
    ],
    post_cond="Trạng thái mạng của từng trạm ATM luôn được phản ánh chính xác từng giây."
)

add_figure(os.path.join(DIAGRAMS_DIR, "hinh_2_2_22_seq_heartbeat.png"), "Hình 2.2.16: Biểu đồ trình tự chức năng Heartbeat & Tự phục hồi kết nối", width=Inches(5.5))

# --- 2.2.12. KHÓA THẺ TỰ ĐỘNG ---
add_heading_3('2.2.12. Chức năng Khóa thẻ tự động khi nhập sai mã PIN 3 lần.')
add_p('Đây là cơ chế phòng thủ trọng yếu chống lại các cuộc tấn công dò quét mật mã vét cạn (Brute-force Attack), ngăn chặn kẻ xấu chiếm đoạt tiền khi nhặt được thẻ của người khác.')

add_figure(os.path.join(DIAGRAMS_DIR, "hinh_2_2_23_uc_khoathe.png"), "Hình 2.2.17: Biểu đồ Use case chức năng Khóa thẻ tự động khi sai PIN 3 lần", width=Inches(4.5))

add_usecase_spec_table(
    caption="Bảng 2.2.12: Đặc tả Use Case Khóa thẻ tự động khi nhập sai mã PIN 3 lần",
    uc_id="UC-12",
    uc_name="Khóa thẻ tự động khi nhập sai mã PIN 3 lần",
    actor="Hệ thống bảo mật / Kẻ xâm nhập",
    trigger="Người dùng nhập sai mã PIN lần thứ 3 liên tiếp",
    pre_cond="Thẻ ATM đang ở trạng thái mở khóa bình thường.",
    main_flow_steps=[
        "Người dùng nhập sai mã PIN lần thứ 3 tại màn hình đăng nhập.",
        "Server tiếp nhận gói tin đăng nhập, đối chiếu mã PIN thất bại.",
        "Server tăng biến đếm số lần sai trong cơ sở dữ liệu: UPDATE TheATM SET SoLanSaiPIN = SoLanSaiPIN + 1 WHERE SoThe = @soThe.",
        "Server kiểm tra điều kiện: Nếu SoLanSaiPIN >= 3, Server lập tức kích hoạt lệnh khóa vĩnh viễn: UPDATE TheATM SET IsLocked = 1 WHERE SoThe = @soThe.",
        "Server trả về gói tin LOGIN_FAIL|Thẻ của quý khách đã bị khóa do nhập sai mã PIN quá 3 lần.",
        "Client hiển thị thông báo khẩn cấp màu đỏ cảnh báo thẻ bị khóa và yêu cầu chủ thẻ mang căn cước công dân ra chi nhánh ngân hàng để mở lại thẻ.",
        "Máy ATM tự động đẩy thẻ ra ngoài khe thẻ hoặc giữ thẻ và đưa giao diện trở lại trạng thái chờ ban đầu."
    ],
    alt_flow_steps=[
        "A1: Người dùng nhập đúng mã PIN ở lần thứ 1 hoặc lần thứ 2 -> Server hoàn nguyên biến đếm SoLanSaiPIN = 0."
    ],
    post_cond="Thẻ ATM bị khóa vĩnh viễn trên toàn hệ thống cơ sở dữ liệu ngân hàng."
)

add_figure(os.path.join(DIAGRAMS_DIR, "hinh_2_2_24_seq_khoathe.png"), "Hình 2.2.18: Biểu đồ trình tự chức năng Khóa thẻ tự động khi sai PIN 3 lần", width=Inches(5.5))

# --- 2.3. BIỂU ĐỒ LỚP ---
add_heading_2('2.3. Biểu đồ lớp hệ thống (Class Diagram).')
add_p('Hệ thống được xây dựng theo kiến trúc hướng đối tượng (OOP) phân tầng chặt chẽ. Cấu trúc mô hình dữ liệu lõi bao gồm 6 lớp đối tượng cơ sở liên kết chặt chẽ với nhau thông qua các mối quan hệ quan hệ thực thể (ERD), phục vụ toàn diện cho hoạt động của cả máy chủ và máy trạm:')

add_bullet('Lớp TaiKhoan: Quản lý thông tin tài khoản tiền gửi thanh toán (SoTaiKhoan, MaKH, SoDu, TrangThai). Cung cấp các phương thức kiểm tra số dư (KiemTraSoDu), trừ tiền an toàn (TruTien) và cộng tiền (CongTien).')
add_bullet('Lớp TheATM: Đại diện cho thẻ vật lý của khách hàng (SoThe, SoTaiKhoan, MaPIN, SoLanSaiPIN, IsLocked). Đảm nhiệm vai trò xác thực mật mã cá nhân và cơ chế khóa thẻ.')
add_bullet('Lớp KhachHang: Đại diện cho chủ sở hữu tài khoản (MaKH, HoTen, CCCD, SoDienThoai).')
add_bullet('Lớp GiaoDich: Lưu trữ nhật ký biến động số dư và sao kê tài chính (MaGD, SoTaiKhoan, MaATM, LoaiGD, SoTien, ThoiGian).')
add_bullet('Lớp MayATM: Quản lý hạ tầng thiết bị ngoại vi (MaATM, TenTram, ViTri, TongTienMat, TrangThai).')
add_bullet('Lớp ChiTietChuyenKhoan: Kế thừa thông tin giao dịch để ghi nhận thông tin tài khoản thụ hưởng và nội dung tin nhắn chuyển tiền.')

add_figure(os.path.join(DIAGRAMS_DIR, "hinh_2_2_26_class_diagram.png"), "Hình 2.2.26: Biểu đồ lớp hệ thống (Class Diagram)", width=Inches(5.8))

doc.add_page_break()

# =============================================================
# CHƯƠNG 3: GIAO DIỆN SẢN PHẨM
# =============================================================
add_heading_1('CHƯƠNG 3: GIAO DIỆN SẢN PHẨM')

add_heading_2('3.1. Giao diện Đăng nhập thẻ ATM & Bàn phím số PINPad trên Vỏ máy Kiosk.')
add_p('Màn hình đăng nhập được nhúng trực tiếp vào khung vỏ máy Kiosk ATM mô phỏng thực tế (Form1). Khung máy trang bị đầy đủ các thành phần phần cứng gồm: Khe đưa thẻ ATM vào, Bàn phím số cảm ứng PINPad để nhập mật mã an toàn, Khay nhả tiền mặt vật lý, và Đèn LED báo hiệu trạng thái hoạt động của trạm.')

add_figure(os.path.join(UI_DIR, "ui_login.png"), "Hình 3.1: Giao diện Đăng nhập thẻ ATM & Bàn phím số PINPad trên Vỏ máy Kiosk", width=Inches(5.5))

add_heading_2('3.2. Giao diện Menu tính năng chính & Hiển thị số dư tài khoản.')
add_p('Sau khi đăng nhập thành công, giao diện chuyển sang màn hình Menu chính (UcScreenMenu). Hệ thống chào đón đích danh chủ thẻ bằng họ và tên lấy từ cơ sở dữ liệu, hiển thị số dư tài khoản khả dụng được định dạng tiền tệ chuyên nghiệp, cùng với 5 nút bấm chức năng giao dịch lớn với icon trực quan.')

add_figure(os.path.join(UI_DIR, "ui_menu.png"), "Hình 3.2: Giao diện Menu tính năng chính & Hiển thị số dư tài khoản", width=Inches(5.5))

add_heading_2('3.3. Giao diện Rút tiền mặt với các phím tắt chọn nhanh và khay tiền.')
add_p('Giao diện rút tiền mặt (UcScreenWithdraw) cung cấp các phím chọn nhanh những hạn mức phổ biến nhất (100.000 VNĐ, 200.000 VNĐ, 500.000 VNĐ, 1.000.000 VNĐ, 2.000.000 VNĐ) giúp tiết kiệm thời gian thao tác cho khách hàng. Ngoài ra, phím chức năng "Số khác" cho phép người dùng rút số tiền tùy biến là bội số của 50.000 VNĐ.')

add_figure(os.path.join(UI_DIR, "ui_withdraw.png"), "Hình 3.3: Giao diện Rút tiền mặt với các phím tắt chọn nhanh và khay tiền", width=Inches(5.5))

add_heading_2('3.4. Giao diện Chuyển khoản liên tài khoản 24/7 với xác thực danh tính.')
add_p('Giao diện chuyển khoản (UcScreenTransfer) được thiết kế hiện đại và an toàn. Khi người dùng nhập đủ số tài khoản người nhận, hệ thống tự động gọi Socket về Server để truy vấn họ tên người thụ hưởng và hiển thị nổi bật trên giao diện, giúp khách hàng kiểm tra chính xác người nhận trước khi bấm nút xác nhận chuyển tiền.')

add_figure(os.path.join(UI_DIR, "ui_transfer.png"), "Hình 3.4: Giao diện Chuyển khoản liên tài khoản 24/7 với xác thực danh tính", width=Inches(5.5))

add_heading_2('3.5. Giao diện Đổi mã PIN thẻ ATM bảo mật.')
add_p('Màn hình đổi mã PIN (UcScreenChangePin) yêu cầu khách hàng xác thực 3 trường thông tin: Mã PIN cũ, Mã PIN mới (6 chữ số), và Xác nhận mã PIN mới. Các trường nhập liệu được mã hóa bằng ký tự chấm tròn đen bảo mật để chống nhìn trộm.')

add_figure(os.path.join(UI_DIR, "ui_changepin.png"), "Hình 3.5: Giao diện Đổi mã PIN thẻ ATM bảo mật", width=Inches(5.5))

add_heading_2('3.6. Giao diện Truy vấn lịch sử 5 giao dịch gần nhất & Preview Biên lai nhiệt.')
add_p('Màn hình lịch sử giao dịch (UcScreenHistory) trình bày 5 giao dịch biến động số dư gần nhất dưới dạng lưới phân màu sắc trực quan (màu xanh lá cây cho giao dịch nhận tiền/cộng tiền, màu đỏ cho giao dịch rút tiền/chuyển đi). Đồng thời, cửa sổ FormReceipt hiển thị hình ảnh cuộn giấy in nhiệt sắc nét có mã vạch barcode giao dịch.')

add_figure(os.path.join(UI_DIR, "ui_history_receipt.png"), "Hình 3.6: Giao diện Truy vấn lịch sử 5 giao dịch gần nhất & Preview Biên lai nhiệt", width=Inches(5.5))

add_heading_2('3.7. Hóa đơn biên lai sao kê in nhiệt xuất ra file Notepad.')
add_p('Tính năng xuất biên lai ra ứng dụng Notepad cho phép khách hàng lưu trữ hóa đơn điện tử vào máy tính cá nhân. Nội dung văn bản được căn chỉnh tỷ lệ chuẩn xác như một tờ hóa đơn in nhiệt thực tế từ máy ATM ngân hàng.')

add_figure(os.path.join(UI_DIR, "ui_notepad_receipt.png"), "Hình 3.7: Hóa đơn biên lai sao kê in nhiệt xuất ra file Notepad", width=Inches(5.5))

add_heading_2('3.8. Bảng điều khiển giám sát mạng lưới ATM NOC Server Dashboard.')
add_p('Giao diện trung tâm điều hành NOC (FormServerDashboard) cung cấp cái nhìn toàn cảnh về tình trạng hoạt động của toàn bộ mạng lưới ATM ngân hàng. Bảng điều khiển tích hợp 4 thẻ KPI động, danh sách bảng lưới trạng thái từng trạm, và hộp thoại Live Event Log ghi nhận từng nhịp tim mạng và sự kiện giao dịch.')

add_figure(os.path.join(UI_DIR, "ui_noc_dashboard.png"), "Hình 3.8: Bảng điều khiển giám sát mạng lưới ATM NOC Server Dashboard", width=Inches(5.5))

add_heading_2('3.9. Hộp thoại Modal Đặt chế độ bảo trì trạm ATM từ xa.')
add_p('Hộp thoại cho phép người quản trị lựa chọn chính xác cây ATM cần bảo trì từ danh sách thả xuống, nhập lý do kỹ thuật và nhấn xác nhận. Ngay lập tức, lệnh bảo trì được truyền qua Socket để tạm ngưng phục vụ cây ATM đó.')

add_figure(os.path.join(UI_DIR, "ui_baotri_modal.png"), "Hình 3.9: Hộp thoại Modal Đặt chế độ bảo trì trạm ATM từ xa", width=Inches(5.5))

add_heading_2('3.10. Hộp thoại Modal Nạp quỹ tiền mặt (Tiếp quỹ các mệnh giá vào khay ATM).')
add_p('Giao diện tiếp quỹ tiền mặt cho phép người quản lý nạp thêm tiền vào trạm ATM với các nút chọn nhanh 50 triệu, 100 triệu, 200 triệu hoặc nhập số tiền bất kỳ. Số dư quỹ tại trạm và tổng quỹ toàn hệ thống được cập nhật tăng ngay tức khắc.')

add_figure(os.path.join(UI_DIR, "ui_tiepquy_modal.png"), "Hình 3.10: Hộp thoại Modal Nạp quỹ tiền mặt (Tiếp quỹ các mệnh giá vào khay ATM)", width=Inches(5.5))

add_heading_2('3.11. Cấu trúc tổ chức Solution 3 tầng trong Visual Studio 2022.')
add_p('Hệ thống được tổ chức thành một Solution hoàn chỉnh gồm 3 project độc lập: Bank.Common (tầng dùng chung DTO, DatabaseHelper), Bank.Server (máy chủ dịch vụ trung tâm và NOC Dashboard), và Bank.Client (phần mềm máy khách Kiosk ATM). Cấu trúc mã nguồn đạt chuẩn mực công nghiệp, dễ bảo trì và dễ dàng nâng cấp mở rộng.')

add_figure(os.path.join(UI_DIR, "ui_solution_structure.png"), "Hình 3.11: Cấu trúc tổ chức Solution 3 tầng trong Visual Studio 2022", width=Inches(5.5))

doc.add_page_break()

# =============================================================
# KẾT LUẬN & DANH MỤC TÀI LIỆU THAM KHẢO
# =============================================================
add_heading_1('KẾT LUẬN')

add_p('Sau thời gian nghiêm túc nghiên cứu lý thuyết, phân tích nghiệp vụ ngân hàng và hiện thực hóa mã nguồn trên nền tảng công nghệ Microsoft .NET và C#, nhóm sinh viên chúng em đã hoàn thành xuất sắc đề tài "Phát triển phần mềm Desktop Application để quản lý hệ thống giao dịch ngân hàng và mạng lưới ATM phân tán", đạt được trọn vẹn tất cả các mục tiêu kỹ thuật và nghiệp vụ đề ra ban đầu.', indent=True)

add_p('Những kết quả nổi bật mà đề tài đã đạt được:', bold=True, indent=False)
add_bullet('Về mặt kiến trúc: Xây dựng thành công mô hình mạng Client - Server phân tán hoạt động trên nền giao thức Socket TCP/IP hiệu năng cao. Hệ thống cho phép nhiều cây ATM hoạt động độc lập và đồng thời kết nối về máy chủ trung tâm ổn định.')
add_bullet('Về mặt nghiệp vụ: Hoàn thiện 12 tính năng then chốt của một hệ sinh thái ATM hiện đại: Đăng nhập xác thực mã PIN, Vấn tin số dư, Rút tiền mặt, Chuyển khoản liên tài khoản 24/7, Đổi mã PIN, Xem lịch sử giao dịch, In biên lai nhiệt, Giám sát NOC Dashboard, Bảo trì từ xa, Tiếp quỹ tiền mặt, Heartbeat tự phục hồi kết nối và Khóa thẻ tự động khi nhập sai PIN quá 3 lần.')
add_bullet('Về xử lý kỹ thuật nâng cao: Giải quyết triệt để vấn đề rút tiền trùng lặp (Race Condition) bằng giải pháp khóa dòng dữ liệu Row-Level Lock (WITH (UPDLOCK, ROWLOCK)) trong phạm vi SqlTransaction cấp độ cô lập cao, bảo đảm tuyệt đối tính toàn vẹn tài chính.')
add_bullet('Về mặt giao diện người dùng: Thiết kế giao diện ATM Kiosk chân thực, sinh động, dễ tiếp cận; trung tâm điều hành NOC Dashboard trực quan với các chỉ số KPI cập nhật thời gian thực.')

add_p('Hạn chế và hướng phát triển trong tương lai:', bold=True, indent=False)
add_bullet('Do giới hạn về trang thiết bị vật lý trong môi trường học tập, hệ thống hiện đang mô phỏng phần cứng khay tiền và máy in nhiệt qua giao diện đồ họa và tập tin văn bản. Trong tương lai, nhóm sẽ nghiên cứu tích hợp chuẩn giao tiếp phần cứng XFS (eXtensions for Financial Services) để điều khiển trực tiếp đầu đọc thẻ từ và mô-tơ nhả tiền thật.')
add_bullet('Nghiên cứu nâng cấp giao thức truyền thông Socket sang cơ chế mã hóa TLS/SSL 1.3 và thuật toán băm mã PIN kết hợp Salt (SHA-256 / AES-256) nhằm gia tăng cấp độ an ninh mạng theo tiêu chuẩn PCI-DSS của các tổ chức thẻ quốc tế.')
add_bullet('Mở rộng kết nối API liên ngân hàng (NAPAS) và phát triển ứng dụng di động Mobile Banking đồng bộ để phục vụ rút tiền bằng mã QR không cần thẻ vật lý.')

add_p('Nhóm chúng em xin bày tỏ lòng biết ơn chân thành và sâu sắc nhất tới thầy hướng dẫn TS. TRẦN TRUNG đã luôn tận tình định hướng, chỉ dạy và giúp đỡ nhóm hoàn thành tốt đề tài này!', indent=True)

add_p('', space_after=12, indent=False)
add_heading_1('DANH MỤC TÀI LIỆU THAM KHẢO')

tai_lieu_items = [
    "[1] TS. Trần Trung (2025), Slide bài giảng và Tập bài giảng thực hành môn Lập trình .NET, Khoa Công nghệ Thông tin - Trường Đại học Điện Lực (EPU).",
    "[2] Phương Lan, Hoàng Đức Hải (2022), Lập trình Windows với C#.NET và Microsoft SQL Server, Nhà xuất bản Lao động – Xã hội.",
    "[3] Microsoft Learn (2024), Socket Programming in C# and .NET Desktop Application Architecture, Microsoft Documentation.",
    "[4] Microsoft Corporation (2023), Transaction Locking and Row Versioning Guide in Microsoft SQL Server 2022, Microsoft Technical Docs.",
    "[5] Jeffrey Richter (2020), CLR via C# (4th Edition), Microsoft Press.",
    "[6] Ian Sommerville (2021), Software Engineering (10th Edition), Pearson Education."
]

for tl in tai_lieu_items:
    add_p(tl, align=WD_ALIGN_PARAGRAPH.JUSTIFY, size=13, space_after=6, indent=False)

# Lưu file kết quả
doc.save(OUT_DOCX)
print(f"Báo cáo Word đã được tạo thành công tại: {OUT_DOCX}")

# Copy sang thư mục Artifact để người dùng tải về dễ dàng
shutil.copyfile(OUT_DOCX, ARTIFACT_DOCX)
print(f"Đã copy báo cáo sang Artifact tại: {ARTIFACT_DOCX}")
