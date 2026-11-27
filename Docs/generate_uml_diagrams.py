# -*- coding: utf-8 -*-
"""
Script tạo đầy đủ các biểu đồ UML (Use Case, Sequence, Class Diagram) cho Báo cáo Chuyên đề .NET
Hệ thống: EPU Core Banking & Mạng lưới Cây ATM Phân tán
"""

import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches

OUT_DIR = r"D:\BCNET\EPU_BankSystem\Docs\generated_diagrams"
os.makedirs(OUT_DIR, exist_ok=True)

def draw_actor(ax, x, y, name="Khách hàng", color="#72C3F3"):
    # Head
    head = patches.Circle((x, y), 0.35, facecolor=color, edgecolor="black", lw=1.5)
    ax.add_patch(head)
    # Body
    ax.plot([x, x], [y - 0.35, y - 1.2], color="black", lw=2)
    # Arms
    ax.plot([x - 0.6, x + 0.6], [y - 0.7, y - 0.7], color="black", lw=2)
    # Legs
    ax.plot([x, x - 0.5], [y - 1.2, y - 1.9], color="black", lw=2)
    ax.plot([x, x + 0.5], [y - 1.2, y - 1.9], color="black", lw=2)
    # Name
    ax.text(x, y - 2.2, name, ha="center", fontsize=9, fontweight="bold")

def draw_usecase(ax, x, y, text, w=3.6, h=1.4, color="#72C3F3"):
    ellipse = patches.Ellipse((x, y), w, h, facecolor=color, edgecolor="black", lw=1.5)
    ax.add_patch(ellipse)
    ax.text(x, y, text, ha="center", va="center", fontsize=9, fontweight="bold", wrap=True)

# 1. HÌNH 2.1.1: Use Case Tổng Quát
def gen_uc_general():
    fig, ax = plt.subplots(figsize=(10, 8))
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 12)
    ax.axis("off")

    # Boundary box
    rect = patches.Rectangle((3.5, 0.5), 7.5, 11, facecolor="#F8FAFC", edgecolor="#334155", lw=2, linestyle="--")
    ax.add_patch(rect)
    ax.text(7.25, 11.2, "HỆ THỐNG GIAO DỊCH ATM & NGÂN HÀNG LÕI (EPU BANK)", ha="center", fontsize=11, fontweight="bold", color="#0F172A")

    # Actor Khách hàng (trái)
    draw_actor(ax, 1.5, 6.5, "Khách hàng\n(Customer)")

    # Actor Quản trị viên / NOC (phải)
    draw_actor(ax, 12.5, 6.5, "Quản trị viên\n(Admin/NOC)")

    # Use cases
    ucs = [
        (7.25, 10.0, "Đăng nhập thẻ & PIN"),
        (7.25, 8.8, "Vấn tin số dư tài khoản"),
        (7.25, 7.6, "Rút tiền mặt tại ATM"),
        (7.25, 6.4, "Chuyển khoản liên TK 24/7"),
        (7.25, 5.2, "Truy vấn lịch sử giao dịch"),
        (7.25, 4.0, "Đổi mã PIN thẻ ATM"),
        (7.25, 2.8, "In biên lai sao kê in nhiệt"),
        (7.25, 1.6, "Giám sát trạm & Tiếp quỹ ATM"),
    ]

    for x, y, title in ucs:
        draw_usecase(ax, x, y, title, w=4.0, h=0.9, color="#93C5FD")

    # Lines from Khách hàng
    for i in range(7):
        y_tgt = ucs[i][1]
        ax.plot([1.9, 5.2], [5.8, y_tgt], color="black", lw=1.2)

    # Lines from Admin
    ax.plot([12.1, 9.3], [5.8, ucs[0][1]], color="black", lw=1.2, linestyle=":")
    ax.plot([12.1, 9.3], [5.8, ucs[4][1]], color="black", lw=1.2, linestyle=":")
    ax.plot([12.1, 9.3], [5.8, ucs[7][1]], color="black", lw=1.2)

    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "hinh_2_1_1_uc_tong_quat.png"), dpi=200, bbox_inches="tight")
    plt.close()

# 2. Function Use Cases (Đơn giản cho từng mục)
def gen_func_uc(filename, actor_name, uc_name, sub_ucs=None):
    fig, ax = plt.subplots(figsize=(6, 3.5))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6)
    ax.axis("off")

    draw_actor(ax, 1.8, 3.5, actor_name)
    draw_usecase(ax, 6.5, 3.5, uc_name, w=4.5, h=1.6, color="#72C3F3")
    ax.annotate("", xy=(4.2, 3.5), xytext=(2.4, 3.0), arrowprops=dict(arrowstyle="->", lw=1.5, color="black"))

    if sub_ucs:
        y_pos = [4.8, 2.2]
        for idx, (sub_name, rel) in enumerate(sub_ucs):
            y_s = y_pos[idx]
            draw_usecase(ax, 7.8, y_s, sub_name, w=3.0, h=0.9, color="#BAE6FD")
            ax.annotate(f"<<{rel}>>", xy=(6.5, 3.5), xytext=(7.8, y_s),
                        arrowprops=dict(arrowstyle="<-", lw=1.2, linestyle="--", color="#0284C7"),
                        fontsize=8, ha="center")

    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, filename), dpi=200, bbox_inches="tight")
    plt.close()

# 3. Sequence Diagram Generator
def gen_sequence(filename, lifelines, messages):
    """
    lifelines: list of (name, type) - type: 'actor', 'boundary', 'control', 'entity'
    messages: list of (from_idx, to_idx, text, is_return, is_sync)
    """
    n_lines = len(lifelines)
    fig_w = max(7, n_lines * 2.2)
    fig_h = max(5, len(messages) * 0.65 + 2.5)

    fig, ax = plt.subplots(figsize=(fig_w, fig_h))
    ax.set_xlim(-0.5, n_lines * 2.5)
    y_top = len(messages) * 0.8 + 1.5
    ax.set_ylim(-0.5, y_top + 1.0)
    ax.axis("off")

    xs = [i * 2.5 + 1.0 for i in range(n_lines)]

    # Draw Lifelines Header
    for i, (name, ltype) in enumerate(lifelines):
        x = xs[i]
        # Box header
        rect = patches.FancyBboxPatch((x - 0.9, y_top - 0.3), 1.8, 0.7,
                                     boxstyle="round,pad=0.1",
                                     facecolor="#E0F2FE" if ltype != "actor" else "#FEF08A",
                                     edgecolor="#0284C7" if ltype != "actor" else "#CA8A04", lw=1.5)
        ax.add_patch(rect)
        ax.text(x, y_top + 0.05, name, ha="center", va="center", fontsize=8.5, fontweight="bold")

        # Vertical dashed line
        ax.plot([x, x], [y_top - 0.3, 0.2], color="#64748B", linestyle="--", lw=1.2)

    # Draw Messages
    for step, msg_data in enumerate(messages):
        f_idx, t_idx, text = msg_data[0], msg_data[1], msg_data[2]
        is_return = msg_data[3] if len(msg_data) > 3 else False
        y = y_top - 0.8 - step * 0.75

        xf = xs[f_idx]
        xt = xs[t_idx]

        # Activation bar
        ax.plot([xt, xt], [y - 0.2, y + 0.2], color="#0284C7", lw=4, solid_capstyle="round")

        linestyle = "--" if is_return else "-"
        color = "#DC2626" if is_return else "#0F172A"
        arr_style = "<-" if is_return else "->"

        ax.annotate(f"{step + 1}: {text}",
                    xy=(xt, y), xytext=(xf, y),
                    arrowprops=dict(arrowstyle="->", lw=1.2, linestyle=linestyle, color=color),
                    fontsize=8, ha="center", va="bottom",
                    bbox=dict(boxstyle="square,pad=0.1", facecolor="white", edgecolor="none", alpha=0.85))

    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, filename), dpi=200, bbox_inches="tight")
    plt.close()

# 4. Class Diagram
def gen_class_diagram():
    fig, ax = plt.subplots(figsize=(10, 7.5))
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 11)
    ax.axis("off")

    def draw_class(ax, x, y, name, attrs, methods, w=3.2, h=2.6, color="#E0F2FE"):
        rect = patches.Rectangle((x, y), w, h, facecolor=color, edgecolor="#0369A1", lw=1.5)
        ax.add_patch(rect)
        # Title bar
        ax.plot([x, x + w], [y + h - 0.5, y + h - 0.5], color="#0369A1", lw=1.5)
        ax.text(x + w / 2, y + h - 0.25, name, ha="center", va="center", fontsize=9.5, fontweight="bold")
        # Attributes
        y_text = y + h - 0.75
        for a in attrs:
            ax.text(x + 0.15, y_text, a, fontsize=8)
            y_text -= 0.25
        # Separator
        ax.plot([x, x + w], [y_text - 0.05, y_text - 0.05], color="#0369A1", lw=1)
        y_text -= 0.3
        # Methods
        for m in methods:
            ax.text(x + 0.15, y_text, m, fontsize=8, color="#047857")
            y_text -= 0.25

    # 4 Classes
    draw_class(ax, 0.8, 7.5, "TaiKhoan",
               ["- SoTaiKhoan: string", "- MaKH: string", "- SoDu: decimal", "- TrangThai: string"],
               ["+ KiemTraSoDu()", "+ TruTien()", "+ CongTien()"], h=2.5)

    draw_class(ax, 5.2, 7.5, "TheATM",
               ["- SoThe: string", "- SoTaiKhoan: string", "- MaPIN: string", "- SoLanSaiPIN: int", "- IsLocked: bool"],
               ["+ KiemTraPIN()", "+ KhoaThe()", "+ ResetSaiPIN()"], h=2.7)

    draw_class(ax, 9.6, 7.5, "KhachHang",
               ["- MaKH: string", "- HoTen: string", "- CCCD: string", "- SoDienThoai: string"],
               ["+ LayThongTin()", "+ CapNhatSDT()"], h=2.3)

    draw_class(ax, 0.8, 3.2, "GiaoDich",
               ["- MaGD: string", "- SoTaiKhoan: string", "- MaATM: string", "- LoaiGD: string", "- SoTien: decimal", "- ThoiGian: DateTime"],
               ["+ GhiNhatKy()", "+ LayLichSu()"], h=2.8)

    draw_class(ax, 5.2, 3.2, "MayATM",
               ["- MaATM: string", "- TenTram: string", "- ViTri: string", "- TongTienMat: decimal", "- TrangThai: string"],
               ["+ CapNhatTien()", "+ CapNhatTrangThai()"], h=2.6)

    draw_class(ax, 9.6, 3.2, "ChiTietChuyenKhoan",
               ["- MaGD: string", "- SoTKNhan: string", "- NoiDung: string"],
               ["+ GhiChiTiet()", "+ LayNguoiNhan()"], h=2.2)

    # Connections
    ax.annotate("", xy=(4.0, 8.8), xytext=(5.2, 8.8), arrowprops=dict(arrowstyle="<->", lw=1.5, color="black"))
    ax.text(4.6, 9.0, "1 - 1", fontsize=8, ha="center")

    ax.annotate("", xy=(8.4, 8.8), xytext=(9.6, 8.8), arrowprops=dict(arrowstyle="<->", lw=1.5, color="black"))
    ax.text(9.0, 9.0, "1 - n", fontsize=8, ha="center")

    ax.annotate("", xy=(2.4, 7.5), xytext=(2.4, 6.0), arrowprops=dict(arrowstyle="->", lw=1.5, color="black"))
    ax.text(2.6, 6.7, "1 - n", fontsize=8)

    ax.annotate("", xy=(4.0, 4.5), xytext=(5.2, 4.5), arrowprops=dict(arrowstyle="->", lw=1.5, color="black"))
    ax.text(4.6, 4.7, "n - 1", fontsize=8, ha="center")

    ax.annotate("", xy=(4.0, 3.8), xytext=(9.6, 3.8), arrowprops=dict(arrowstyle="->", lw=1.2, linestyle="--", color="black"))
    ax.text(6.8, 4.0, "1 - 1", fontsize=8, ha="center")

    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "hinh_2_2_26_class_diagram.png"), dpi=200, bbox_inches="tight")
    plt.close()

print("Generating all UML diagrams...")

# Generate General UC
gen_uc_general()

# Generate Individual Use Case & Sequence Diagrams
# 1. Đăng nhập
gen_func_uc("hinh_2_2_1_uc_login.png", "Khách hàng", "Đăng nhập thẻ & PIN", [("Xác thực PIN", "include"), ("Khóa thẻ sai 3 lần", "extend")])
gen_sequence("hinh_2_2_2_seq_login.png",
             [("Khách hàng", "actor"), ("frmLogin", "boundary"), ("AtmSocket", "control"), ("DatabaseHelper", "entity")],
             [(0, 1, "Cắm thẻ & nhập mã PIN"),
              (1, 2, "Gửi LOGIN|SoThe|PIN"),
              (2, 3, "KiemTraDangNhap(SoThe, PIN)"),
              (3, 2, "AccountDTO (Hợp lệ, Số dư)", True),
              (2, 1, "LOGIN_SUCCESS|Họ tên|Số dư", True),
              (1, 0, "Chuyển vào Màn hình Menu chính", True)])

# 2. Vấn tin số dư (Menu)
gen_func_uc("hinh_2_2_3_uc_sodu.png", "Khách hàng", "Vấn tin số dư tài khoản")
gen_sequence("hinh_2_2_4_seq_sodu.png",
             [("Khách hàng", "actor"), ("frmMenu", "boundary"), ("AtmSession", "control"), ("TaiKhoan", "entity")],
             [(0, 1, "Chọn Menu tài khoản"),
              (1, 2, "Đọc CurrentBalance"),
              (2, 3, "Truy xuất số dư thực tế"),
              (3, 2, "Số dư khả dụng VNĐ", True),
              (2, 1, "Hiển thị số dư lên giao diện", True),
              (1, 0, "Khách hàng theo dõi số dư", True)])

# 3. Rút tiền mặt
gen_func_uc("hinh_2_2_5_uc_ruttien.png", "Khách hàng", "Rút tiền mặt tại ATM", [("Kiểm tra số dư", "include"), ("Trừ tiền khay máy", "include")])
gen_sequence("hinh_2_2_6_seq_ruttien.png",
             [("Khách hàng", "actor"), ("frmWithdraw", "boundary"), ("BankServer", "control"), ("DatabaseHelper (Lock)", "entity")],
             [(0, 1, "Chọn mệnh giá (vd: 500.000đ)"),
              (1, 2, "Socket: WITHDRAW|SoThe|500000"),
              (2, 3, "BeginTransaction + ROWLOCK (TaiKhoan)"),
              (3, 3, "Kiểm tra số dư & Trừ tiền"),
              (3, 2, "Commit Transaction + Số dư mới", True),
              (2, 1, "WITHDRAW_SUCCESS|Nhả tiền khay", True),
              (1, 0, "Nhận tiền mặt & In thông báo", True)])

# 4. Chuyển khoản
gen_func_uc("hinh_2_2_7_uc_chuyenkhoan.png", "Khách hàng", "Chuyển khoản liên TK 24/7", [("Tra cứu người nhận", "include"), ("Transaction kép", "include")])
gen_sequence("hinh_2_2_8_seq_chuyenkhoan.png",
             [("Khách hàng", "actor"), ("frmTransfer", "boundary"), ("BankServer", "control"), ("DatabaseHelper", "entity")],
             [(0, 1, "Nhập STK nhận (1002)"),
              (1, 2, "Socket: CHECK_ACC|1002"),
              (2, 3, "KiemTraTaiKhoan(1002)"),
              (3, 1, "Hiển thị: Trần Thị Bình", True),
              (0, 1, "Nhập số tiền & xác nhận"),
              (1, 2, "Socket: TRANSFER|1001|1002|Tien"),
              (2, 3, "SqlTransaction (Trừ 1001, Cộng 1002)"),
              (3, 2, "Commit + Ghi ChiTietChuyenKhoan", True),
              (2, 1, "TRANSFER_SUCCESS", True),
              (1, 0, "Thông báo chuyển khoản thành công", True)])

# 5. Đổi mã PIN
gen_func_uc("hinh_2_2_9_uc_doipin.png", "Khách hàng", "Đổi mã PIN thẻ ATM")
gen_sequence("hinh_2_2_10_seq_doipin.png",
             [("Khách hàng", "actor"), ("frmChangePin", "boundary"), ("AtmSocket", "control"), ("TheATM (DB)", "entity")],
             [(0, 1, "Nhập PIN cũ & PIN mới 6 số"),
              (1, 2, "Gửi CHANGE_PIN|SoThe|PinCu|PinMoi"),
              (2, 3, "DoiMaPIN(SoThe, PinCu, PinMoi)"),
              (3, 2, "UPDATE TheATM SET MaPIN=...", True),
              (2, 1, "CHANGE_PIN_SUCCESS", True),
              (1, 0, "Thông báo đổi PIN thành công", True)])

# 6. Lịch sử giao dịch
gen_func_uc("hinh_2_2_11_uc_history.png", "Khách hàng", "Truy vấn lịch sử giao dịch")
gen_sequence("hinh_2_2_12_seq_history.png",
             [("Khách hàng", "actor"), ("frmHistory", "boundary"), ("AtmSocket", "control"), ("GiaoDich (DB)", "entity")],
             [(0, 1, "Chọn Lịch sử giao dịch"),
              (1, 2, "Gửi GET_HISTORY|SoTaiKhoan"),
              (2, 3, "SELECT TOP 5 FROM GiaoDich"),
              (3, 2, "Danh sách 5 giao dịch gần nhất", True),
              (2, 1, "Đổ dữ liệu lên DataGridView (+/-)", True),
              (1, 0, "Xem sao kê 5 giao dịch", True)])

# 7. In biên lai
gen_func_uc("hinh_2_2_13_uc_receipt.png", "Khách hàng", "In & Xuất biên lai in nhiệt")
gen_sequence("hinh_2_2_14_seq_receipt.png",
             [("Khách hàng", "actor"), ("frmReceipt", "boundary"), ("Notepad/IO", "control"), ("File System", "entity")],
             [(0, 1, "Bấm nút In Biên lai / Sao kê"),
              (1, 1, "Tạo cuộn giấy in nhiệt + Barcode"),
              (0, 1, "Bấm In ra file Text (Notepad)"),
              (1, 2, "File.WriteAllText(BienLai_*.txt)"),
              (2, 3, "Lưu file hóa đơn vào ổ đĩa"),
              (1, 2, "Process.Start(notepad.exe, path)"),
              (2, 0, "Mở cửa sổ Notepad chứa hóa đơn", True)])

# 8. Giám sát NOC Server
gen_func_uc("hinh_2_2_15_uc_noc.png", "Quản trị viên", "Giám sát Mạng lưới ATM NOC", [("Xem KPI thời gian thực", "include"), ("Live Event Log", "include")])
gen_sequence("hinh_2_2_16_seq_noc.png",
             [("Admin", "actor"), ("frmDashboard", "boundary"), ("AtmManager", "control"), ("MayATM (DB)", "entity")],
             [(0, 1, "Khởi chạy Server Dashboard"),
              (1, 2, "AtmManager.Initialize()"),
              (2, 3, "LoadAtmFromDatabase()"),
              (3, 2, "Danh sách các cây ATM", True),
              (2, 1, "Cập nhật 4 thẻ KPI & Grid", True),
              (2, 1, "Bật Timer quét Watchdog 3s", True),
              (1, 0, "Hiển thị màn hình điều hành NOC", True)])

# 9. Bảo trì trạm ATM
gen_func_uc("hinh_2_2_17_uc_baotri.png", "Quản trị viên", "Đặt chế độ Bảo trì ATM từ xa")
gen_sequence("hinh_2_2_18_seq_baotri.png",
             [("Admin", "actor"), ("frmDashboard", "boundary"), ("AtmManager", "control"), ("ATM Client", "boundary")],
             [(0, 1, "Bấm Đặt chế độ Bảo trì"),
              (1, 1, "Mở Popup: Chọn ATM03"),
              (0, 1, "Xác nhận Đặt bảo trì"),
              (1, 2, "SetAtmStatus('ATM03', 'Bảo trì')"),
              (2, 3, "Heartbeat phản hồi MAINTENANCE"),
              (3, 3, "Đổi đèn: STATUS BẢO TRÌ"),
              (3, 3, "Khóa chức năng Đăng nhập/Rút tiền"),
              (2, 1, "Ghi Log NOC: Máy ATM03 Bảo trì", True)])

# 10. Tiếp quỹ tiền mặt ATM
gen_func_uc("hinh_2_2_19_uc_tiepquy.png", "Quản trị viên", "Nạp quỹ tiền mặt ATM")
gen_sequence("hinh_2_2_20_seq_tiepquy.png",
             [("Admin", "actor"), ("frmDashboard", "boundary"), ("DatabaseHelper", "entity"), ("MayATM", "entity")],
             [(0, 1, "Bấm Nạp quỹ tiền mặt"),
              (1, 1, "Chọn ATM01 & Mệnh giá 50 Triệu"),
              (0, 1, "Bấm Xác nhận nạp tiền"),
              (1, 2, "CapNhatTienMatMayATM(ATM01, -50M)"),
              (2, 3, "UPDATE MayATM SET TongTienMat += 50M"),
              (3, 1, "Cộng dồn số dư quỹ trên Grid", True),
              (1, 0, "Ghi Live Log NOC: Đã nạp 50M", True)])

# 11. Tự phục hồi kết nối (Heartbeat)
gen_func_uc("hinh_2_2_21_uc_heartbeat.png", "Hệ thống Mạng", "Heartbeat & Tự phục hồi kết nối")
gen_sequence("hinh_2_2_22_seq_heartbeat.png",
             [("ATM Client", "boundary"), ("Socket TCP", "control"), ("AtmManager (Watchdog)", "control"), ("NOC Log", "boundary")],
             [(0, 1, "Gửi HEARTBEAT|ATM03 mỗi 4s"),
              (1, 2, "ProcessHeartbeat(ATM03)"),
              (2, 2, "Cập nhật LastHeartbeat = Now"),
              (2, 3, "Nếu đang Offline -> Chuyển Online"),
              (2, 3, "Ghi Log: [TỰ PHỤC HỒI] ATM03 Online"),
              (2, 0, "HEARTBEAT_ACK|OK", True)])

# 12. Khóa thẻ tự động 3 lần sai
gen_func_uc("hinh_2_2_23_uc_khoathe.png", "Hệ thống Bảo mật", "Khóa thẻ tự động sai PIN 3 lần")
gen_sequence("hinh_2_2_24_seq_khoathe.png",
             [("Khách hàng", "actor"), ("frmLogin", "boundary"), ("DatabaseHelper", "control"), ("TheATM", "entity")],
             [(0, 1, "Nhập sai PIN lần 3"),
              (1, 2, "KiemTraDangNhap(SoThe, PIN)"),
              (2, 3, "TangSoLanSaiPIN(SoThe)"),
              (3, 3, "UPDATE TheATM SET IsLocked = 1"),
              (3, 2, "Thẻ đã bị khóa vĩnh viễn", True),
              (2, 1, "Báo lỗi khóa thẻ, từ chối giao dịch", True),
              (1, 0, "Yêu cầu liên hệ ngân hàng mở khóa", True)])

# Class diagram
gen_class_diagram()

print("All 26 UML diagrams generated successfully in:", OUT_DIR)
