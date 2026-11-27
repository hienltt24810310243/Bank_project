import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import nsdecls, qn
import os

doc = docx.Document()

# Setup margins (TCVN)
for section in doc.sections:
    section.top_margin = Inches(0.79)     # 2.0 cm
    section.bottom_margin = Inches(0.79)  # 2.0 cm
    section.left_margin = Inches(1.18)    # 3.0 cm
    section.right_margin = Inches(0.79)   # 2.0 cm

# Helper styles
def set_cell_background(cell, color_hex):
    shading_elm = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{color_hex}"/>')
    cell._tc.get_or_add_tcPr().append(shading_elm)

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(f'<w:tcMar {nsdecls("w")}><w:top w:w="{top}" w:type="dxa"/><w:bottom w:w="{bottom}" w:type="dxa"/><w:left w:w="{left}" w:type="dxa"/><w:right w:w="{right}" w:type="dxa"/></w:tcMar>')
    tcPr.append(tcMar)

def add_header(title, level=1):
    h = doc.add_paragraph()
    h.paragraph_format.keep_with_next = True
    run = h.add_run(title)
    run.font.name = 'Times New Roman'
    run.bold = True
    if level == 1:
        run.font.size = Pt(16)
        run.font.color.rgb = RGBColor(0, 51, 102) # Navy
        h.paragraph_format.space_before = Pt(14)
        h.paragraph_format.space_after = Pt(6)
    elif level == 2:
        run.font.size = Pt(13.5)
        run.font.color.rgb = RGBColor(0, 85, 153) # Medium Blue
        h.paragraph_format.space_before = Pt(10)
        h.paragraph_format.space_after = Pt(4)
    else:
        run.font.size = Pt(12)
        run.font.color.rgb = RGBColor(30, 41, 59)
        h.paragraph_format.space_before = Pt(6)
        h.paragraph_format.space_after = Pt(2)
    return h

def add_p(text, bold_prefix='', italic=False, space_after=4):
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.25
    p.paragraph_format.space_after = Pt(space_after)
    if bold_prefix:
        r_pre = p.add_run(bold_prefix)
        r_pre.font.name = 'Times New Roman'
        r_pre.font.size = Pt(11.5)
        r_pre.bold = True
    if text:
        r = p.add_run(text)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(11.5)
        r.italic = italic
    return p

def add_bullet(text, bold_prefix=''):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.line_spacing = 1.2
    p.paragraph_format.space_after = Pt(3)
    if bold_prefix:
        r_pre = p.add_run(bold_prefix)
        r_pre.font.name = 'Times New Roman'
        r_pre.font.size = Pt(11)
        r_pre.bold = True
    if text:
        r = p.add_run(text)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(11)
    return p

# ----------------- COVER PAGE -----------------
p_top = doc.add_paragraph()
p_top.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p_top.add_run("BỘ CÔNG THƯƠNG\nTRƯỜNG ĐẠI HỌC ĐIỆN LỰC\nKHOA CÔNG NGHỆ THÔNG TIN\n")
r.font.name = 'Times New Roman'
r.font.size = Pt(12)
r.bold = True
r.font.color.rgb = RGBColor(0, 51, 102)

r_line = p_top.add_run("-------------------- *** --------------------\n\n\n")
r_line.font.name = 'Times New Roman'
r_line.font.size = Pt(10)

p_title = doc.add_paragraph()
p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
r_title1 = p_title.add_run("TÀI LIỆU ĐẶC TẢ YÊU CẦU PHẦN MỀM\n(SOFTWARE REQUIREMENTS SPECIFICATION - SRS)\n\n")
r_title1.font.name = 'Times New Roman'
r_title1.font.size = Pt(18)
r_title1.bold = True
r_title1.font.color.rgb = RGBColor(180, 20, 20)

r_sub = p_title.add_run("ĐỀ TÀI: HỆ THỐNG GIAO DỊCH NGÂN HÀNG LÕI (CORE BANKING)\nVÀ TRUNG TÂM GIÁM SÁT MẠNG LƯỚI ATM PHÂN TÁN (EPU BANK NOC)\nTHEO CHUẨN IEEE STD 830-1998\n\n\n")
r_sub.font.name = 'Times New Roman'
r_sub.font.size = Pt(14)
r_sub.bold = True
r_sub.font.color.rgb = RGBColor(0, 51, 102)

p_info = doc.add_paragraph()
p_info.paragraph_format.left_indent = Inches(1.2)
p_info.paragraph_format.line_spacing = 1.3
runs_info = [
    ("Học phần: ", "Chuyên đề Lập trình .NET / Lập trình Mạng"),
    ("Ngôn ngữ & Nền tảng: ", "C# 13.0, .NET 10.0 Windows Forms, TCP Socket"),
    ("Cơ sở dữ liệu: ", "Microsoft SQL Server 2022 (ACID Row-Level Locking)"),
    ("Lớp: ", "D19CNPM3"),
    ("Nhóm sinh viên thực hiện: ", "\n"),
    ("  1. Lê Thị Thúy Hiền", " - Nhóm trưởng (Kiến trúc sư Socket TCP & Database)"),
    ("  2. Nguyễn Minh Đức", " - Thành viên (Lập trình Giao dịch Rút tiền & Chuyển khoản)"),
    ("  3. Vũ Bình An", " - Thành viên (Lập trình Lịch sử, Đổi PIN, Biên lai nhiệt)"),
    ("Giảng viên hướng dẫn: ", "TS. Giảng viên phụ trách môn học"),
]
for lbl, val in runs_info:
    r1 = p_info.add_run(lbl)
    r1.font.name = 'Times New Roman'
    r1.font.size = Pt(11.5)
    r1.bold = True
    r2 = p_info.add_run(val + "\n")
    r2.font.name = 'Times New Roman'
    r2.font.size = Pt(11.5)

p_bot = doc.add_paragraph()
p_bot.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_bot.paragraph_format.space_before = Pt(40)
r_bot = p_bot.add_run("HÀ NỘI - 2026")
r_bot.font.name = 'Times New Roman'
r_bot.font.size = Pt(12)
r_bot.bold = True

doc.add_page_break()

# ----------------- TABLE OF CONTENTS / SUMMARY -----------------
add_header("MỤC LỤC TỔNG QUAN", level=1)
add_p("1. GIỚI THIỆU (INTRODUCTION)")
add_p("2. MÔ TẢ TỔNG QUAN HỆ THỐNG (OVERALL DESCRIPTION)")
add_p("3. YÊU CẦU GIAO DIỆN HỆ THỐNG (EXTERNAL INTERFACE REQUIREMENTS)")
add_p("4. ĐẶC TẢ YÊU CẦU CHỨC NĂNG (SYSTEM FEATURES / FUNCTIONAL REQUIREMENTS)")
add_p("5. YÊU CẦU PHI CHỨC NĂNG (NON-FUNCTIONAL REQUIREMENTS)")
add_p("6. MÔ HÌNH HÓA VÀ ĐẶC TẢ CƠ SỞ DỮ LIỆU (DATABASE SPECIFICATION)")
add_p("7. MA TRẬN TRUY VẾT YÊU CẦU (REQUIREMENTS TRACEABILITY MATRIX)")

# ----------------- SECTION 1: GIỚI THIỆU -----------------
add_header("1. GIỚI THIỆU (INTRODUCTION)", level=1)

add_header("1.1 Mục đích tài liệu (Purpose)", level=2)
add_p("Tài liệu Đặc tả Yêu cầu Phần mềm (Software Requirements Specification - SRS) này mô tả chi tiết, đầy đủ và chuẩn hóa toàn bộ các yêu cầu chức năng, yêu cầu phi chức năng, kiến trúc kỹ thuật và giao diện truyền thông của dự án: Hệ thống Giao dịch Ngân hàng Lõi & Giám sát Mạng lưới Cây ATM Phân tán (EPU Core Banking & Distributed ATM NOC System).")
add_p("Tài liệu được biên soạn làm căn cứ nghiệm thu, đánh giá kỹ thuật, kiểm thử phần mềm (Testing & QA) và hướng dẫn triển khai thực tế theo tiêu chuẩn kỹ thuật phần mềm quốc tế IEEE Std 830-1998.")

add_header("1.2 Phạm vi sản phẩm (Product Scope)", level=2)
add_p("Hệ thống phần mềm được thiết kế và triển khai trên nền tảng .NET 10.0 (C# 13), bao gồm hai cấu phần chính hoạt động phân tán qua mạng TCP Socket:")
add_bullet("Máy chủ Ngân hàng Lõi & Trung tâm Giám sát (Bank.Server - EPU Bank NOC): Tiếp nhận, điều phối các gói tin giao dịch ngân hàng theo giao thức TCP cổng 8888; quản trị trạng thái máy ATM thời gian thực qua nhịp tim (Heartbeat 4s/Watchdog 10s); giám sát quỹ tiền mặt, phát hiện rủi ro đăng nhập gian lận và khóa thẻ tức thời; cung cấp màn hình giám sát trực quan trung tâm.", "1. Core Banking Server: ")
add_bullet("Ứng dụng Kiosk ATM Client (Bank.Client): Chạy độc lập tại từng máy trạm vật lý hoặc máy ảo phân tán; cung cấp giao diện Kiosk hiện đại với 6 màn hình nghiệp vụ (Login, Menu, Rút tiền, Chuyển khoản 24/7, Đổi PIN, Lịch sử sao kê) kèm mô phỏng phần cứng bàn phím số PINPad, khe cắm thẻ và khay nhả tiền mặt.", "2. Distributed ATM Client: ")
add_bullet("Thư viện dùng chung (Bank.Common): Chứa lớp mô hình thực thể (AccountDTO, AtmTerminalDTO, TransactionDTO) và tầng truy xuất cơ sở dữ liệu Microsoft SQL Server (DatabaseHelper) có tích hợp khóa dòng Pessimistic Row-Level Lock và băm mật khẩu SHA-256.", "3. Core Data Layer: ")

add_header("1.3 Định nghĩa và Thuật ngữ viết tắt (Definitions & Acronyms)", level=2)
table_term = doc.add_table(rows=1, cols=3)
table_term.alignment = WD_TABLE_ALIGNMENT.CENTER
headers = ["Thuật ngữ", "Tên đầy đủ / Ý nghĩa", "Mô tả trong phạm vi dự án"]
hdr_cells = table_term.rows[0].cells
for idx, text in enumerate(headers):
    hdr_cells[idx].text = text
    set_cell_background(hdr_cells[idx], "003366")
    set_cell_margins(hdr_cells[idx], 120, 120, 150, 150)
    for p in hdr_cells[idx].paragraphs:
        for r in p.runs:
            r.font.name = 'Times New Roman'
            r.font.size = Pt(10.5)
            r.bold = True
            r.font.color.rgb = RGBColor(255, 255, 255)

terms = [
    ("SRS", "Software Requirements Specification", "Tài liệu đặc tả yêu cầu phần mềm theo chuẩn IEEE 830."),
    ("NOC", "Network Operations Center", "Trung tâm điều hành và giám sát mạng lưới máy ATM từ xa."),
    ("Socket TCP", "Transmission Control Protocol Socket", "Giao thức truyền thông tin cậy hướng kết nối tầng vận chuyển (Port 8888)."),
    ("PIN", "Personal Identification Number", "Mã số định danh cá nhân 6 chữ số dùng để xác thực chủ thẻ ATM."),
    ("SHA-256", "Secure Hash Algorithm 256-bit", "Thuật toán băm một chiều mật mã hóa an toàn lưu trữ mã PIN trong SQL Server."),
    ("Row-Level Lock", "Khóa dữ liệu mức dòng CSDL", "Cơ chế WITH (UPDLOCK, ROWLOCK) chống tranh chấp dữ liệu rút tiền đồng thời."),
    ("Heartbeat", "Tín hiệu nhịp tim mạng", "Gói tin định kỳ (mỗi 4s) giữa Client và Server nhằm xác định trạng thái sống/chết."),
    ("Session Timeout", "Hết hạn phiên do bất động", "Cơ chế tự động đăng xuất và đẩy thẻ sau 60 giây không có bất kỳ tương tác nào."),
    ("Concurrent Login", "Đăng nhập bất thường đồng thời", "Phát hiện cùng 1 thẻ đăng nhập ở 2 trạm ATM khác nhau trong khoảng thời gian hẹp.")
]

for row_idx, (t, f, d) in enumerate(terms):
    row = table_term.add_row()
    c0, c1, c2 = row.cells
    c0.text = t
    c1.text = f
    c2.text = d
    bg = "F0F4F8" if row_idx % 2 == 1 else "FFFFFF"
    for c in [c0, c1, c2]:
        set_cell_background(c, bg)
        set_cell_margins(c, 80, 80, 120, 120)
        for p in c.paragraphs:
            for r in p.runs:
                r.font.name = 'Times New Roman'
                r.font.size = Pt(10)

# ----------------- SECTION 2: MÔ TẢ TỔNG QUAN -----------------
add_header("2. MÔ TẢ TỔNG QUAN HỆ THỐNG (OVERALL DESCRIPTION)", level=1)

add_header("2.1 Bối cảnh và Mô hình Kiến trúc Hệ thống", level=2)
add_p("Hệ thống hoạt động theo mô hình Client-Server phân tán đa luồng (Multi-threaded Distributed Architecture). Toàn bộ dữ liệu tài khoản, thẻ và lịch sử giao dịch được tập trung duy nhất tại cơ sở dữ liệu SQL Server phía Máy chủ Ngân hàng. Các cây ATM hoạt động như những Kiosk mỏng (Thin Client), không lưu dữ liệu tài chính tại chỗ mà truyền gói tin Socket TCP mã hóa UTF-8 lên máy chủ để xử lý.")
add_bullet("Tầng Khách hàng (Client Tier): Chạy trên Windows Forms, tự động bắt sự kiện tương tác chuột/phím vật lý, hiển thị phản hồi tức thì, kết nối Socket TCP tới IP máy chủ.", "• ")
add_bullet("Tầng Ứng dụng & Dịch vụ Mạng (Server Tier): Lắng nghe tại cổng TCP 8888, phân bổ luồng qua ThreadPool (Task.Run), điều phối nhịp tim Heartbeat, kiểm tra gian lận phiên đồng thời.", "• ")
add_bullet("Tầng Cơ sở dữ liệu (Database Tier): Microsoft SQL Server 2022, quản lý toàn vẹn dữ liệu ACID với 8 bảng chuẩn hóa 3NF, xử lý Transaction và Khóa dòng Row-Level Lock.", "• ")

add_header("2.2 Các Nhóm Tác nhân Người dùng (User Classes)", level=2)
add_bullet("Khách hàng cá nhân sở hữu thẻ ATM của EPU Bank; sử dụng giao diện Kiosk để thực hiện các giao dịch tiền mặt, chuyển khoản, đổi PIN và in sao kê.", "1. Khách hàng dùng thẻ (End User / Customer): ")
add_bullet("Chuyên viên vận hành hệ thống tại phòng NOC; sử dụng màn hình FormServerDashboard để theo dõi tình trạng trạm, chuyển chế độ bảo trì, tiếp quỹ tiền mặt và giám sát an ninh mạng.", "2. Quản trị viên mạng lưới (NOC Administrator): ")
add_bullet("Nhân viên phụ trách bảo dưỡng, nạp tiền hoặc sửa chữa phần cứng trạm ATM theo lệnh điều phối của NOC.", "3. Kỹ thuật viên trạm (Field Technician): ")

add_header("2.3 Môi trường Vận hành (Operating Environment)", level=2)
add_bullet("Hệ điều hành: Windows 10 / Windows 11 (hỗ trợ cả x64 và ARM64).", "• ")
add_bullet("Môi trường thực thi: Microsoft .NET 10.0 Runtime (Windows Desktop SDK).", "• ")
add_bullet("Hệ quản trị CSDL: Microsoft SQL Server 2019 / 2022 / SQLEXPRESS.", "• ")
add_bullet("Hạ tầng truyền thông: Mạng LAN, WAN hoặc VPN (Radmin VPN / ZeroTier) hỗ trợ giao thức TCP/IP.", "• ")

# ----------------- SECTION 3: YÊU CẦU GIAO DIỆN HỆ THỐNG -----------------
add_header("3. YÊU CẦU GIAO DIỆN HỆ THỐNG (EXTERNAL INTERFACE REQUIREMENTS)", level=1)

add_header("3.1 Giao diện Người dùng (User Interfaces - UI)", level=2)
add_p("Hệ thống cung cấp hai bộ giao diện WinForms hiện đại chuẩn Theme Dark/Navy Blue cao cấp:")
add_bullet("Khung Kiosk Kèm 3 Nút macOS, ComboBox chọn trạm (ATM01, ATM02, ATM03), ô cấu hình IP/Port Server, đèn trạng thái STATUS BADGE, khay nhận tiền, khe cắm thẻ và bàn phím số Hardware PinPad.", "1. Form1 (ATM Kiosk Container): ")
add_bullet("Khung nhập số thẻ 16 số, mã PIN 6 số với nút mắt ẩn/hiện mật khẩu, nút Đăng nhập và Hủy bỏ, nhãn cảnh báo động.", "2. UcScreenLogin (Màn hình Đăng nhập): ")
add_bullet("Banner chào họ tên chủ thẻ in hoa, nhãn số dư khả dụng, 4 ô Tile lớn (1. Rút tiền, 2. Chuyển khoản, 3. Đổi PIN, 4. Lịch sử), nút Đăng xuất / Trả thẻ.", "3. UcScreenMenu (Menu Chính): ")
add_bullet("Hiển thị số dư hiện tại, 6 phím chọn mệnh giá nhanh (100k, 200k, 500k, 1M, 2M, Tiền khác), ô nhập tiền tự do, nút Quay lại Menu và Xác nhận rút.", "4. UcScreenWithdraw (Rút tiền mặt): ")
add_bullet("Ô nhập STK thụ hưởng kèm nút 'Kiểm tra tên' tự động tra cứu, nhãn hiển thị tên người nhận, ô nhập số tiền, ô nội dung chuyển khoản, nút Xác nhận.", "5. UcScreenTransfer (Chuyển khoản 24/7): ")
add_bullet("3 ô nhập mật mã bảo mật (PIN hiện tại, PIN mới, Xác nhận PIN mới), quy tắc 6 chữ số, nút Xác nhận đổi.", "6. UcScreenChangePin (Đổi mã PIN): ")
add_bullet("Bảng danh sách 5 giao dịch gần nhất (Thời gian, Loại giao dịch, Số tiền có màu +/- và Trạng thái), nút In Biên Lai / Sao kê.", "7. UcScreenHistory (Lịch sử giao dịch): ")
add_bullet("Mô phỏng tờ giấy in nhiệt màu trắng, tiêu đề EPU Bank, mã giao dịch TXN, thời gian, mã vạch Barcode, bảng kê chi tiết, nút in ra tệp Notepad .txt.", "8. FormReceipt (Biên lai in nhiệt): ")
add_bullet("4 thẻ số liệu tổng quan (Tổng trạm, Online, Offline, Bảo trì), 4 nút lệnh (Bảo trì, Kích hoạt, Nạp quỹ +50M, Làm mới), bảng JTable chi tiết từng trạm và khung Live Event Log.", "9. FormServerDashboard (NOC Dashboard): ")

add_header("3.2 Giao diện Phần cứng Mô phỏng (Hardware Interfaces)", level=2)
add_bullet("Cho phép người dùng bấm click để giả lập hành vi cắm thẻ khách hàng mẫu (Card An: 9704000000001001 / Card Bình: 9704000000001002).", "• Khe cắm thẻ ATM (Card Slot): ")
add_bullet("Bàn phím 12 nút cứng (phím 0 - 9, phím CLEAR xóa ký tự, phím ENTER xác nhận), tương thích việc gõ trực tiếp từ bàn phím máy tính hoặc chuột cảm ứng.", "• Bàn phím số PinPad (Hardware Keypad): ")
add_bullet("Hiển thị hiệu ứng sáng đèn và thông báo đẩy tiền mặt ('💵 VUI LÒNG NHẬN 500.000 VNĐ 💵') khi giao dịch rút tiền thành công.", "• Khay nhả tiền mặt (Cash Tray): ")

add_header("3.3 Giao diện Truyền thông & Giao thức Mạng (Communications Interface)", level=2)
add_p("Hệ thống giao tiếp hoàn toàn qua giao thức TCP Socket cổng 8888, định dạng gói tin chuỗi UTF-8 dạng COMMAND|arg1|arg2...:")
add_bullet("REGISTER_ATM|maAtm|tenTram -> Phản hồi: REGISTER_SUCCESS|maAtm|Status", "• Đăng ký trạm: ")
add_bullet("HEARTBEAT|maAtm|[soThe] -> Phản hồi: HEARTBEAT_ACK|maAtm|OK hoặc MAINTENANCE hoặc KICK_OUT|lyDo", "• Nhịp tim định kỳ: ")
add_bullet("LOGIN|soThe|pin|maAtm -> Phản hồi: LOGIN_SUCCESS|hoTen|soDu|soTaiKhoan hoặc LOGIN_FAIL|lyDo", "• Đăng nhập thẻ: ")
add_bullet("LOGOUT|soThe|maAtm -> Phản hồi: LOGOUT_SUCCESS", "• Đăng xuất / Timeout: ")
add_bullet("WITHDRAW|soThe|soTien|maAtm -> Phản hồi: WITHDRAW_SUCCESS|soTien|soDuMoi hoặc WITHDRAW_FAIL|lyDo", "• Rút tiền: ")
add_bullet("TRANSFER|stkGui|stkNhan|soTien|noiDung|maAtm -> Phản hồi: TRANSFER_SUCCESS|soTien|soDuMoi", "• Chuyển khoản 24/7: ")
add_bullet("CHANGE_PIN|soThe|oldPin|newPin -> Phản hồi: CHANGE_PIN_SUCCESS|msg hoặc CHANGE_PIN_FAIL|msg", "• Đổi PIN: ")
add_bullet("HISTORY|soTaiKhoan -> Phản hồi: HISTORY_SUCCESS|thoiGian#loai#tien#trangThai;... hoặc HISTORY_EMPTY", "• Tra cứu lịch sử: ")

# ----------------- SECTION 4: ĐẶC TẢ YÊU CẦU CHỨC NĂNG -----------------
add_header("4. ĐẶC TẢ YÊU CẦU CHỨC NĂNG (SYSTEM FUNCTIONAL REQUIREMENTS)", level=1)

func_list = [
    ("FR-01", "Xác thực Thẻ & Mã PIN", "Hệ thống xác thực số thẻ 16 số và mã PIN. Mã PIN được băm SHA-256 so khớp với CSDL. Hỗ trợ cơ chế Hybrid PIN. Nếu sai quá 3 lần liên tiếp, tự động khóa cứng thẻ (IsLocked=1) và từ chối giao dịch."),
    ("FR-02", "Quản lý Phiên & Tự động Đăng xuất (Inactivity Timeout 60s)", "Khi người dùng đã đăng nhập vào hệ thống, nếu không có bất kỳ thao tác chuột hoặc bàn phím nào trong vòng 60 giây (1 phút), hệ thống kích hoạt cơ chế Timeout: tự động gửi lệnh LOGOUT lên Server, đẩy thẻ ra khay và quay về màn hình Đăng nhập để bảo vệ tài khoản."),
    ("FR-03", "Phát hiện Đăng nhập Bất thường Đồng thời (Concurrent Multi-ATM Login)", "Server duy trì danh sách các phiên đang hoạt động. Nếu phát hiện một số thẻ đang có phiên tại ATM01 lại tiếp tục đăng nhập thành công tại ATM02 (hoặc trong khoảng cách thời gian phi thực tế < 2 phút): Server lập tức Khóa thẻ tạm thời, từ chối phiên mới tại ATM02 và kích hoạt cờ KICK_OUT để cây ATM01 tự động đẩy thẻ người dùng ra ngay lập tức."),
    ("FR-04", "Vấn tin Số dư Khả dụng", "Hiển thị tức thì số dư khả dụng của tài khoản sau khi đăng nhập thành công. Định dạng tiền tệ phân cách hàng nghìn chuẩn '#,### VNĐ'. Tự động cập nhật mỗi khi có biến động số dư."),
    ("FR-05", "Rút tiền mặt & Chống Rút lố (Row-Level Locking)", "Cho phép rút các mệnh giá nhanh (100k, 200k, 500k, 1M, 2M) hoặc nhập số tiền khác là bội số của 50.000 VNĐ. Hạn mức tối đa 5.000.000 VNĐ/lần. Áp dụng lệnh SQL 'WITH (UPDLOCK, ROWLOCK)' khóa mức dòng ngăn ngừa 100% Race Condition và Double-spending. Trừ số dư tài khoản và trừ quỹ tiền máy ATM."),
    ("FR-06", "Chuyển khoản Liên tài khoản 24/7", "Khách hàng nhập STK người nhận, bấm 'Kiểm tra tên' hệ thống tự động tra cứu tên chủ thẻ từ Server. Xác nhận chuyển tiền: kiểm tra số dư đủ (sau khi trừ phải còn tối thiểu 50.000 VNĐ duy trì). Thực hiện trong Transaction: trừ tiền người gửi, cộng tiền người nhận, ghi 2 bản ghi lịch sử giao dịch tương ứng."),
    ("FR-07", "Đổi mã PIN Thẻ ATM", "Khách hàng nhập mã PIN hiện tại, nhập mã PIN mới và xác nhận lại mã PIN mới. Kiểm tra PIN mới phải đủ đúng 6 chữ số và khác PIN cũ. Băm mã PIN mới bằng SHA-256 và cập nhật vào bảng TheATM."),
    ("FR-08", "Vấn tin 5 Giao dịch Gần nhất", "Truy vấn 5 giao dịch phát sinh gần nhất từ cơ sở dữ liệu. Hiển thị bảng gồm: Thời gian giao dịch, Loại nghiệp vụ, Số tiền (tô màu xanh kèm dấu '+' cho tiền vào, màu đỏ kèm dấu '-' cho tiền ra) và Trạng thái giao dịch."),
    ("FR-09", "In Biên lai In nhiệt & Xuất file TXT", "Mô phỏng mẫu giấy in nhiệt ATM với đầy đủ thông tin: Logo ngân hàng, Mã TXN sinh ngẫu nhiên theo ngày giờ, Trạm ATM, Tên chủ thẻ, STK ẩn (9704 **** **** 1001), bảng kê chi tiết 5 giao dịch, số dư khả dụng, mã vạch Barcode. Cho phép xuất file .txt và tự động mở bằng ứng dụng Notepad của Windows."),
    ("FR-10", "Giám sát Mạng lưới Trạm ATM Thời gian thực (NOC Server)", "Hiển thị bảng danh mục toàn bộ các cây trạm ATM trong hệ thống với các chỉ số: Mã ATM, Tên trạm, Địa chỉ vị trí, Trạng thái (Online / Offline / Bảo trì), Địa chỉ IP kết nối, Độ trễ nhịp tim Heartbeat (Vừa xong / Xs trước), Tổng quỹ tiền mặt hiện có, và Tổng số lệnh giao dịch thực hiện."),
    ("FR-11", "Điều khiển Từ xa Trạng thái Trạm (Remote Maintenance)", "Quản trị viên NOC có thể bấm nút chuyển trạng thái một cây ATM sang 'Bảo trì'. Ngay lập tức, cây ATM đó trên Client sẽ hiển thị trạng thái STATUS: BẢO TRÌ và từ chối mọi yêu cầu đút thẻ đăng nhập của khách hàng. Khi bật lại 'Kích hoạt Hoạt động', cây ATM trở lại trạng thái sẵn sàng phục vụ."),
    ("FR-12", "Tiếp quỹ Tiền mặt Trạm Từ xa (+50 Triệu)", "Cho phép quản trị viên NOC nạp thêm tiền vào khay tiền của trạm ATM được chọn (+50.000.000 VNĐ) để trạm không bị cạn quỹ phục vụ rút tiền."),
    ("FR-13", "Ghi Nhật ký Mạng lưới Thời gian thực (Live Network Event Log)", "Mọi biến cố trong mạng lưới: Trạm kết nối, Trạm mất kết nối, Rút tiền, Chuyển khoản, Đổi PIN, Nhập sai mật khẩu, Đăng nhập đồng thời gian lận... đều được ghi lại với mốc thời gian [HH:mm:ss] và phân loại màu sắc hiển thị tại khung Console của NOC.")
]

for fid, fname, fdesc in func_list:
    add_header(f"{fid}: {fname}", level=2)
    add_p(fdesc)

# ----------------- SECTION 5: YÊU CẦU PHI CHỨC NĂNG -----------------
add_header("5. YÊU CẦU PHI CHỨC NĂNG (NON-FUNCTIONAL REQUIREMENTS)", level=1)

add_header("5.1 Hiệu năng và Khả năng Đáp ứng (Performance Requirements)", level=2)
add_bullet("Thời gian xử lý các lệnh giao dịch nội bộ (Rút tiền, Tra cứu số dư, Lịch sử) trên mạng LAN < 300ms; qua môi trường mạng diện rộng WAN/VPN < 800ms.", "• Tốc độ phản hồi (Response Time): ")
add_bullet("Máy chủ Socket TCP được tối ưu xử lý bất đồng bộ đa luồng (Async Socket & ThreadPool Task.Run), có khả năng phục vụ đồng thời tối thiểu 50 trạm ATM Kiosk cùng kết nối mà không bị nghẽn (Thread Starvation).", "• Năng lực tải đồng thời (Throughput & Concurrency): ")
add_bullet("Ứng dụng Client chiếm dụng RAM < 60MB; Máy chủ Server NOC chiếm dụng RAM < 120MB trong điều kiện vận hành liên tục 24/7.", "• Tiết kiệm tài nguyên: ")

add_header("5.2 An toàn và Bảo mật (Security Requirements)", level=2)
add_bullet("Mã PIN khách hàng tuyệt đối không lưu dạng Plaintext, 100% được băm bằng thuật toán SHA-256 trước khi lưu vào CSDL.", "• Bảo mật mã PIN: ")
add_bullet("Bảo vệ chống vét cạn (Brute-force): Sai mã PIN 3 lần liên tiếp sẽ lập tức khóa vĩnh viễn thẻ ATM trong CSDL.", "• Chống tấn công Brute-force: ")
add_bullet("Khóa an toàn mức dòng CSDL: Lệnh SELECT ... WITH (UPDLOCK, ROWLOCK) kết hợp SqlTransaction ngăn chặn triệt để tình trạng hai cây ATM rút cùng 1 tài khoản vượt quá số dư (Race Condition / Double-spending).", "• Kiểm soát đồng thời ACID: ")
add_bullet("Phát hiện bất thường và khóa thẻ tức thì khi phát hiện 1 tài khoản đăng nhập ở 2 vị trí phân tán đồng thời.", "• Ngăn ngừa gian lận đa trạm: ")
add_bullet("Cơ chế Session Inactivity Timeout 60s bảo vệ người dùng quên nhận lại thẻ tại cây ATM.", "• Bảo vệ người dùng bỏ quên: ")

add_header("5.3 Độ tin cậy và Tính sẵn sàng (Reliability & Availability)", level=2)
add_bullet("Cơ chế Watchdog Timer tại Server quét nhịp tim mỗi 3 giây. Nếu cây ATM không gửi heartbeat sau 10 giây, Server tự động đánh dấu 'Mất kết nối'.", "• Tự động phát hiện lỗi mạng (Watchdog): ")
add_bullet("Khi đường truyền mạng bị ngắt rồi khôi phục, Client tự động kết nối lại (Auto-reconnect / Self-healing) và đăng ký lại trạm mà không cần khởi động lại ứng dụng.", "• Tự phục hồi kết nối: ")
add_bullet("Tuân thủ 4 thuộc tính ACID (Atomicity, Consistency, Isolation, Durability) của cơ sở dữ liệu ngân hàng.", "• Tính toàn vẹn dữ liệu: ")

# ----------------- SECTION 6: ĐẶC TẢ CƠ SỞ DỮ LIỆU -----------------
add_header("6. MÔ HÌNH HÓA VÀ ĐẶC TẢ DỮ LIỆU (DATABASE SPECIFICATION)", level=1)
add_p("Cơ sở dữ liệu BankATM_DB bao gồm 8 bảng thực thể được thiết kế theo chuẩn dạng chuẩn 3 (3NF):")

db_tables = [
    ("KhachHang", "Lưu trữ thông tin định danh khách hàng cá nhân (MaKH, HoTen, CCCD, SoDienThoai, Email, DiaChi)."),
    ("NhanVien", "Lưu trữ thông tin cán bộ ngân hàng và quản trị viên hệ thống (MaNV, HoTen, ChucVu, MatKhau)."),
    ("TaiKhoan", "Lưu trữ tài khoản thanh toán và số dư tiền gửi ngân hàng (SoTaiKhoan, MaKH, SoDu, NgayMo, TrangThai)."),
    ("TheATM", "Lưu trữ thông tin thẻ ATM liên kết tài khoản (SoThe, SoTaiKhoan, MaPIN, NgayHetHan, SoLanSaiPIN, IsLocked)."),
    ("MayATM", "Lưu trữ danh mục trạm ATM phân tán (MaATM, TenTram, ViTri, TongTienMat, TrangThai)."),
    ("KhayTienATM", "Chi tiết cơ cấu các hộp đựng tiền theo từng mệnh giá tại cây ATM (ID, MaATM, MenhGia, SoLuongTo)."),
    ("GiaoDich", "Nhật ký mọi biến động số dư và giao dịch tài chính (MaGD, SoTaiKhoan, MaATM, LoaiGD, SoTien, SoDuSauGD, ThoiGian, TrangThai)."),
    ("ChiTietChuyenKhoan", "Lưu thông tin bổ sung cho giao dịch chuyển khoản (MaGD, SoTKNhan, NoiDung).")
]

for tname, tdesc in db_tables:
    add_bullet(tdesc, f"Bảng {tname}: ")

# ----------------- SECTION 7: MA TRẬN TRUY VẾT -----------------
add_header("7. MA TRẬN TRUY VẾT YÊU CẦU (REQUIREMENTS TRACEABILITY MATRIX - RTM)", level=1)
table_rtm = doc.add_table(rows=1, cols=4)
table_rtm.alignment = WD_TABLE_ALIGNMENT.CENTER
rtm_hdrs = ["Mã Yêu Cầu", "Tên Chức Năng", "Module Mã Nguồn (.NET)", "Kiểm Thử (Test Case)"]
for idx, text in enumerate(rtm_hdrs):
    c = table_rtm.rows[0].cells[idx]
    c.text = text
    set_cell_background(c, "003366")
    set_cell_margins(c, 100, 100, 120, 120)
    for p in c.paragraphs:
        for r in p.runs:
            r.font.name = 'Times New Roman'
            r.font.size = Pt(10)
            r.bold = True
            r.font.color.rgb = RGBColor(255, 255, 255)

rtm_data = [
    ("FR-01", "Xác thực Thẻ & PIN", "Bank.Client\\Screens\\UcScreenLogin.cs\nBank.Common\\DatabaseHelper.cs", "TC-01: Đúng thẻ đúng PIN\nTC-02: Sai PIN 3 lần khóa thẻ"),
    ("FR-02", "Inactivity Timeout 60s", "Bank.Client\\Form1.cs (_inactivityTimer, IMessageFilter)", "TC-03: Không thao tác 60s tự logout"),
    ("FR-03", "Chống Đăng nhập Đa trạm", "Bank.Server\\Program.cs\nBank.Server\\AtmManager.cs", "TC-04: Đăng nhập ATM01 rồi ATM02 khóa thẻ & đá ATM01"),
    ("FR-04", "Vấn tin Số dư", "Bank.Client\\Screens\\UcScreenMenu.cs", "TC-05: Kiểm tra số dư hiển thị chuẩn"),
    ("FR-05", "Rút tiền mặt Row-Lock", "Bank.Client\\Screens\\UcScreenWithdraw.cs\nDatabaseHelper.RutTien", "TC-06: Rút tiền 500k trừ đúng số dư & quỹ\nTC-07: 2 cây rút cùng lúc không âm tiền"),
    ("FR-06", "Chuyển khoản 24/7", "Bank.Client\\Screens\\UcScreenTransfer.cs\nDatabaseHelper.ChuyenKhoan", "TC-08: Tra cứu tên thụ hưởng\nTC-09: Chuyển tiền thành công"),
    ("FR-07", "Đổi mã PIN", "Bank.Client\\Screens\\UcScreenChangePin.cs\nDatabaseHelper.DoiMaPIN", "TC-10: Đổi mã PIN 6 số và băm SHA-256"),
    ("FR-08", "Vấn tin Lịch sử GD", "Bank.Client\\Screens\\UcScreenHistory.cs", "TC-11: Hiển thị 5 GD gần nhất có màu +/-"),
    ("FR-09", "In Biên lai Nhiệt", "Bank.Client\\FormReceipt.cs", "TC-12: In biên lai & xuất file Notepad"),
    ("FR-10", "Giám sát Mạng lưới NOC", "Bank.Server\\FormServerDashboard.cs\nAtmManager.cs", "TC-13: Nhịp tim Heartbeat 4s & Watchdog 10s"),
    ("FR-11", "Điều khiển Bảo trì", "Bank.Server\\FormServerDashboard.cs", "TC-14: Bật bảo trì -> ATM từ chối đăng nhập"),
    ("FR-12", "Tiếp quỹ Tiền mặt", "Bank.Server\\FormServerDashboard.cs", "TC-15: Nạp quỹ +50M cập nhật thời gian thực")
]

for row_idx, row_vals in enumerate(rtm_data):
    row = table_rtm.add_row()
    bg = "F0F4F8" if row_idx % 2 == 1 else "FFFFFF"
    for c_idx, val in enumerate(row_vals):
        cell = row.cells[c_idx]
        cell.text = val
        set_cell_background(cell, bg)
        set_cell_margins(cell, 80, 80, 100, 100)
        for p in cell.paragraphs:
            for r in p.runs:
                r.font.name = 'Times New Roman'
                r.font.size = Pt(9.5)

# Save document
out_path = r"D:\BCNET\EPU_BankSystem\Docs\SRS_DAC_TA_YEU_CAU_PHAN_MEM_EPU_BANKSYSTEM.docx"
doc.save(out_path)
print(f"SUCCESS: Generated SRS document at: {out_path} ({os.path.getsize(out_path):,} bytes)")
