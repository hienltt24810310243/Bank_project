using System;
using System.Drawing;
using System.Linq;
using System.Windows.Forms;
using Bank.Common;

namespace Bank.Server
{
    public partial class FormServerDashboard : Form
    {
        public bool LoggedOut { get; private set; } = false;
        private Button? btnLogoutNoc;
        private Button? btnUnlockCard;

        public FormServerDashboard() : this(null)
        {
        }

        public FormServerDashboard(DatabaseHelper.AdminLoginResult? adminInfo)
        {
            InitializeComponent();
            ApplyNocTheme();
            AddUnlockCardButton();
            AddLogoutNocButton();
            if (adminInfo != null && adminInfo.ThanhCong)
            {
                lblSubTitle.Text = $"Hội sở chính Ngân hàng Điện Lực (EPU) • Quản trị viên: {adminInfo.HoTen} ({adminInfo.MaNV} - {adminInfo.ChucVu}) • Socket TCP Port 8888";
            }
            HookEvents();
            RefreshData();
        }

        private void AddUnlockCardButton()
        {
            btnUnlockCard = new Button
            {
                AutoSize = true,
                BackColor = Color.FromArgb(5, 150, 105),
                ForeColor = Color.White,
                FlatStyle = FlatStyle.Flat,
                Font = new Font("Segoe UI", 9.5F, FontStyle.Bold),
                Cursor = Cursors.Hand,
                Padding = new Padding(14, 7, 14, 7),
                Margin = new Padding(0, 0, 12, 0),
                Text = "Mở khóa thẻ ATM",
                UseVisualStyleBackColor = false
            };
            btnUnlockCard.FlatAppearance.BorderSize = 0;
            btnUnlockCard.FlatAppearance.MouseOverBackColor = Color.FromArgb(4, 120, 87);
            btnUnlockCard.Click += (s, e) => ShowUnlockCardDialog();
            pnlToolbar.Controls.Add(btnUnlockCard);
        }

        private void AddLogoutNocButton()
        {
            btnLogoutNoc = new Button
            {
                AutoSize = true,
                BackColor = Color.FromArgb(244, 63, 94),
                ForeColor = Color.White,
                FlatStyle = FlatStyle.Flat,
                Font = new Font("Segoe UI", 9.5F, FontStyle.Bold),
                Cursor = Cursors.Hand,
                Padding = new Padding(14, 7, 14, 7),
                Text = "Đăng xuất NOC",
                UseVisualStyleBackColor = false,
                Location = new Point(btnRefresh.Right + 14, btnRefresh.Top)
            };
            btnLogoutNoc.FlatAppearance.BorderSize = 0;
            btnLogoutNoc.FlatAppearance.MouseOverBackColor = Color.FromArgb(225, 29, 72);
            btnLogoutNoc.Click += (s, e) =>
            {
                LoggedOut = true;
                Close();
            };
            pnlToolbar.Controls.Add(btnLogoutNoc);
        }

        private void ApplyNocTheme()
        {
            Color bgLight = Color.FromArgb(255, 248, 251);
            Color bezelPink = Color.FromArgb(255, 228, 238);
            Color tilePink = Color.FromArgb(255, 232, 242);
            Color titleRose = Color.FromArgb(157, 23, 77);
            Color primaryPink = Color.FromArgb(236, 72, 153);
            Color primaryHover = Color.FromArgb(219, 39, 119);
            Color darkInk = Color.FromArgb(80, 7, 36);
            Color mutedInk = Color.FromArgb(131, 88, 108);

            this.BackColor = bgLight;
            tlpMaster.BackColor = bgLight;
            pnlHeader.BackColor = bezelPink;
            lblTitle.ForeColor = titleRose;
            lblSubTitle.ForeColor = mutedInk;
            lblServerBadge.BackColor = Color.White;
            lblServerBadge.ForeColor = primaryHover;
            lblClock.ForeColor = titleRose;

            pnlStatsContainer.BackColor = bgLight;
            tlpStats.BackColor = bgLight;
            Panel[] cards = { pnlCardTotal, pnlCardOnline, pnlCardOffline, pnlCardMaint };
            foreach (var c in cards)
            {
                c.BackColor = Color.White;
                c.BorderStyle = BorderStyle.FixedSingle;
            }
            lblCardTotalTitle.ForeColor = mutedInk;
            lblTotalAtmVal.ForeColor = primaryHover;
            lblCardOnlineTitle.ForeColor = mutedInk;
            lblOnlineVal.ForeColor = Color.FromArgb(5, 150, 105);
            lblCardOfflineTitle.ForeColor = mutedInk;
            lblOfflineVal.ForeColor = Color.FromArgb(244, 63, 94);
            lblCardMaintTitle.ForeColor = mutedInk;
            lblMaintenanceVal.ForeColor = Color.FromArgb(217, 119, 6);

            pnlToolbar.BackColor = bgLight;
            void StyleActionBtn(Button b, Color bg, Color hover)
            {
                b.FlatStyle = FlatStyle.Flat;
                b.FlatAppearance.BorderSize = 0;
                b.FlatAppearance.MouseOverBackColor = hover;
                b.BackColor = bg;
                b.ForeColor = Color.White;
                b.Cursor = Cursors.Hand;
                b.UseVisualStyleBackColor = false;
            }
            StyleActionBtn(btnSetMaintenance, Color.FromArgb(244, 114, 182), primaryPink);
            StyleActionBtn(btnSetOnline, primaryPink, primaryHover);
            StyleActionBtn(btnAddCash, primaryHover, titleRose);
            StyleActionBtn(btnRefresh, titleRose, darkInk);

            splitMain.BackColor = bgLight;
            dgvAtmList.BackgroundColor = Color.White;
            dgvAtmList.GridColor = bezelPink;
            dgvAtmList.EnableHeadersVisualStyles = false;
            dgvAtmList.ColumnHeadersDefaultCellStyle.BackColor = tilePink;
            dgvAtmList.ColumnHeadersDefaultCellStyle.ForeColor = titleRose;
            dgvAtmList.ColumnHeadersDefaultCellStyle.SelectionBackColor = tilePink;
            dgvAtmList.DefaultCellStyle.BackColor = Color.White;
            dgvAtmList.DefaultCellStyle.ForeColor = darkInk;
            dgvAtmList.DefaultCellStyle.SelectionBackColor = tilePink;
            dgvAtmList.DefaultCellStyle.SelectionForeColor = darkInk;

            pnlLogContainer.BackColor = Color.White;
            lblLogHeader.BackColor = tilePink;
            lblLogHeader.ForeColor = titleRose;
            rtbEventLog.BackColor = Color.White;
            rtbEventLog.ForeColor = darkInk;
        }

        private void HookEvents()
        {
            // Tự động căn chỉnh nút Server Badge và Đồng hồ khi kích thước Form thay đổi
            void RepositionHeaderRightElements()
            {
                lblServerBadge.Location = new Point(pnlHeader.Width - lblServerBadge.Width - 25, 16);
                lblClock.Location = new Point(pnlHeader.Width - lblClock.Width - 25, 52);
            }

            pnlHeader.Resize += (s, e) => RepositionHeaderRightElements();
            this.Shown += (s, e) => RepositionHeaderRightElements();

            // Xử lý CellFormatting để giữ đúng màu trạng thái xanh/đỏ/vàng DÙ ĐANG ĐƯỢC CHỌN (SELECT)
            dgvAtmList.CellFormatting += (s, e) =>
            {
                if (e.RowIndex >= 0 && dgvAtmList.Columns[e.ColumnIndex].Name == "TrangThai")
                {
                    string? val = e.Value?.ToString();
                    if (val != null && val.Contains("Hoạt động"))
                    {
                        e.CellStyle.ForeColor = Color.FromArgb(52, 211, 153); // Xanh lá sáng
                        e.CellStyle.SelectionForeColor = Color.FromArgb(52, 211, 153);
                        e.CellStyle.Font = new Font("Segoe UI", 9.5F, FontStyle.Bold);
                    }
                    else if (val != null && val.Contains("Bảo trì"))
                    {
                        e.CellStyle.ForeColor = Color.FromArgb(251, 191, 36); // Vàng cam
                        e.CellStyle.SelectionForeColor = Color.FromArgb(251, 191, 36);
                        e.CellStyle.Font = new Font("Segoe UI", 9.5F, FontStyle.Bold);
                    }
                    else
                    {
                        e.CellStyle.ForeColor = Color.FromArgb(248, 113, 113); // Đỏ cảnh báo
                        e.CellStyle.SelectionForeColor = Color.FromArgb(248, 113, 113);
                        e.CellStyle.Font = new Font("Segoe UI", 9.5F, FontStyle.Bold);
                    }
                }
                else if (e.RowIndex >= 0 && dgvAtmList.Columns[e.ColumnIndex].Name == "MaATM")
                {
                    e.CellStyle.ForeColor = Color.FromArgb(103, 232, 249); // Cyan
                    e.CellStyle.SelectionForeColor = Color.FromArgb(103, 232, 249);
                    e.CellStyle.Font = new Font("Segoe UI", 9.5F, FontStyle.Bold);
                }
            };

            // Lắng nghe sự kiện từ AtmManager
            AtmManager.OnAtmListChanged += () =>
            {
                if (this.IsHandleCreated && !this.IsDisposed)
                {
                    this.BeginInvoke(new Action(RefreshData));
                }
            };

            AtmManager.OnLogMessage += (msg, type) =>
            {
                if (this.IsHandleCreated && !this.IsDisposed)
                {
                    this.BeginInvoke(new Action(() => AppendLog(msg, type)));
                }
            };

            // Nút bấm tương tác
            btnSetMaintenance.Click += (s, e) =>
            {
                ShowSetMaintenanceDialog();
            };

            btnSetOnline.Click += (s, e) =>
            {
                ShowSetOnlineDialog();
            };

            btnAddCash.Click += (s, e) =>
            {
                ShowAddCashDialog();
            };

            btnRefresh.Click += (s, e) =>
            {
                AtmManager.LoadAtmFromDatabase();
                RefreshData();
            };

            // Timer cập nhật đồng hồ và nhịp tim UI mỗi giây
            _refreshTimer.Interval = 1000;
            _refreshTimer.Tick += (s, e) =>
            {
                lblClock.Text = DateTime.Now.ToString("dd/MM/yyyy HH:mm:ss");
                UpdateGridHeartbeats();
            };
            _refreshTimer.Start();
        }

        private string? GetSelectedAtmId()
        {
            if (dgvAtmList.SelectedRows.Count > 0)
            {
                return dgvAtmList.SelectedRows[0].Cells["MaATM"].Value?.ToString();
            }
            MessageBox.Show("Vui lòng chọn một cây ATM trong bảng để thao tác!", "Thông báo", MessageBoxButtons.OK, MessageBoxIcon.Warning);
            return null;
        }

        private void ShowSetMaintenanceDialog()
        {
            var list = AtmManager.GetAllTerminals();
            if (list.Count == 0) return;

            string? preSelectAtm = dgvAtmList.SelectedRows.Count > 0 ? dgvAtmList.SelectedRows[0].Cells["MaATM"].Value?.ToString() : null;

            using (Form dlg = new Form())
            {
                dlg.Text = "CHUYỂN CÂY ATM SANG CHẾ ĐỘ BẢO TRÌ";
                dlg.Size = new Size(460, 260);
                dlg.StartPosition = FormStartPosition.CenterParent;
                dlg.FormBorderStyle = FormBorderStyle.FixedDialog;
                dlg.MaximizeBox = false;
                dlg.MinimizeBox = false;
                dlg.BackColor = Color.FromArgb(17, 24, 39);
                dlg.ForeColor = Color.White;
                dlg.Font = new Font("Segoe UI", 9.5F);

                Label lblAtm = new Label
                {
                    Text = "Chọn Cây ATM cần chuyển sang chế độ Bảo trì:",
                    Location = new Point(30, 20),
                    AutoSize = true,
                    ForeColor = Color.FromArgb(148, 163, 184)
                };

                ComboBox cboAtm = new ComboBox
                {
                    Location = new Point(30, 48),
                    Size = new Size(385, 30),
                    DropDownStyle = ComboBoxStyle.DropDownList,
                    BackColor = Color.FromArgb(30, 41, 59),
                    ForeColor = Color.FromArgb(251, 191, 36),
                    Font = new Font("Segoe UI", 10F, FontStyle.Bold)
                };

                foreach (var item in list)
                {
                    cboAtm.Items.Add($"{item.MaATM} - {item.TenTram} (Trạng thái: {item.DisplayStatus})");
                }

                int selectIdx = 0;
                if (!string.IsNullOrEmpty(preSelectAtm))
                {
                    for (int i = 0; i < list.Count; i++)
                    {
                        if (list[i].MaATM == preSelectAtm) { selectIdx = i; break; }
                    }
                }
                cboAtm.SelectedIndex = selectIdx;

                Label lblNote = new Label
                {
                    Text = "⚠️ Cây ATM sau khi bảo trì sẽ từ chối giao dịch khách hàng.",
                    Location = new Point(30, 92),
                    AutoSize = true,
                    ForeColor = Color.FromArgb(251, 191, 36),
                    Font = new Font("Segoe UI", 9F, FontStyle.Italic)
                };

                Button btnConfirm = new Button
                {
                    Text = "🛠️ Đặt Bảo trì",
                    Location = new Point(30, 135),
                    Size = new Size(190, 42),
                    BackColor = Color.FromArgb(180, 83, 9),
                    ForeColor = Color.White,
                    FlatStyle = FlatStyle.Flat,
                    Font = new Font("Segoe UI", 10F, FontStyle.Bold),
                    Cursor = Cursors.Hand
                };
                btnConfirm.FlatAppearance.BorderSize = 0;

                Button btnCancel = new Button
                {
                    Text = "Hủy bỏ",
                    Location = new Point(235, 135),
                    Size = new Size(180, 42),
                    BackColor = Color.FromArgb(71, 85, 105),
                    ForeColor = Color.White,
                    FlatStyle = FlatStyle.Flat,
                    Font = new Font("Segoe UI", 10F, FontStyle.Bold),
                    Cursor = Cursors.Hand
                };
                btnCancel.FlatAppearance.BorderSize = 0;

                btnConfirm.Click += (btnS, btnE) =>
                {
                    int selectedAtmIndex = cboAtm.SelectedIndex;
                    if (selectedAtmIndex < 0 || selectedAtmIndex >= list.Count) return;
                    string targetAtmId = list[selectedAtmIndex].MaATM;

                    AtmManager.SetAtmStatus(targetAtmId, "Bảo trì");
                    dlg.DialogResult = DialogResult.OK;
                    dlg.Close();

                    MessageBox.Show($"Đã chuyển cây {targetAtmId} ({list[selectedAtmIndex].TenTram}) sang chế độ BẢO TRÌ!\nCây ATM sẽ từ chối giao dịch cho tới khi được kích hoạt lại.", "Thông báo NOC", MessageBoxButtons.OK, MessageBoxIcon.Information);
                };

                btnCancel.Click += (btnS, btnE) => dlg.Close();

                dlg.Controls.AddRange(new Control[] { lblAtm, cboAtm, lblNote, btnConfirm, btnCancel });
                dlg.ShowDialog(this);
            }
        }

        private void ShowSetOnlineDialog()
        {
            var list = AtmManager.GetAllTerminals();
            if (list.Count == 0) return;

            string? preSelectAtm = dgvAtmList.SelectedRows.Count > 0 ? dgvAtmList.SelectedRows[0].Cells["MaATM"].Value?.ToString() : null;

            using (Form dlg = new Form())
            {
                dlg.Text = "KÍCH HOẠT CÂY ATM HOẠT ĐỘNG (ONLINE)";
                dlg.Size = new Size(460, 260);
                dlg.StartPosition = FormStartPosition.CenterParent;
                dlg.FormBorderStyle = FormBorderStyle.FixedDialog;
                dlg.MaximizeBox = false;
                dlg.MinimizeBox = false;
                dlg.BackColor = Color.FromArgb(17, 24, 39);
                dlg.ForeColor = Color.White;
                dlg.Font = new Font("Segoe UI", 9.5F);

                Label lblAtm = new Label
                {
                    Text = "Chọn Cây ATM cần Kích hoạt Hoạt động lại:",
                    Location = new Point(30, 20),
                    AutoSize = true,
                    ForeColor = Color.FromArgb(148, 163, 184)
                };

                ComboBox cboAtm = new ComboBox
                {
                    Location = new Point(30, 48),
                    Size = new Size(385, 30),
                    DropDownStyle = ComboBoxStyle.DropDownList,
                    BackColor = Color.FromArgb(30, 41, 59),
                    ForeColor = Color.FromArgb(52, 211, 153),
                    Font = new Font("Segoe UI", 10F, FontStyle.Bold)
                };

                foreach (var item in list)
                {
                    cboAtm.Items.Add($"{item.MaATM} - {item.TenTram} (Trạng thái: {item.DisplayStatus})");
                }

                int selectIdx = 0;
                if (!string.IsNullOrEmpty(preSelectAtm))
                {
                    for (int i = 0; i < list.Count; i++)
                    {
                        if (list[i].MaATM == preSelectAtm) { selectIdx = i; break; }
                    }
                }
                cboAtm.SelectedIndex = selectIdx;

                Label lblNote = new Label
                {
                    Text = "🟢 Khôi phục cây ATM về trạng thái Online sẵn sàng phục vụ.",
                    Location = new Point(30, 92),
                    AutoSize = true,
                    ForeColor = Color.FromArgb(52, 211, 153),
                    Font = new Font("Segoe UI", 9F, FontStyle.Italic)
                };

                Button btnConfirm = new Button
                {
                    Text = "🟢 Kích hoạt Online",
                    Location = new Point(30, 135),
                    Size = new Size(190, 42),
                    BackColor = Color.FromArgb(5, 150, 105),
                    ForeColor = Color.White,
                    FlatStyle = FlatStyle.Flat,
                    Font = new Font("Segoe UI", 10F, FontStyle.Bold),
                    Cursor = Cursors.Hand
                };
                btnConfirm.FlatAppearance.BorderSize = 0;

                Button btnCancel = new Button
                {
                    Text = "Hủy bỏ",
                    Location = new Point(235, 135),
                    Size = new Size(180, 42),
                    BackColor = Color.FromArgb(71, 85, 105),
                    ForeColor = Color.White,
                    FlatStyle = FlatStyle.Flat,
                    Font = new Font("Segoe UI", 10F, FontStyle.Bold),
                    Cursor = Cursors.Hand
                };
                btnCancel.FlatAppearance.BorderSize = 0;

                btnConfirm.Click += (btnS, btnE) =>
                {
                    int selectedAtmIndex = cboAtm.SelectedIndex;
                    if (selectedAtmIndex < 0 || selectedAtmIndex >= list.Count) return;
                    string targetAtmId = list[selectedAtmIndex].MaATM;

                    AtmManager.SetAtmStatus(targetAtmId, "Online");
                    dlg.DialogResult = DialogResult.OK;
                    dlg.Close();

                    MessageBox.Show($"Đã khôi phục cây {targetAtmId} ({list[selectedAtmIndex].TenTram}) về trạng thái HOẠT ĐỘNG (ONLINE)!", "Thông báo NOC", MessageBoxButtons.OK, MessageBoxIcon.Information);
                };

                btnCancel.Click += (btnS, btnE) => dlg.Close();

                dlg.Controls.AddRange(new Control[] { lblAtm, cboAtm, lblNote, btnConfirm, btnCancel });
                dlg.ShowDialog(this);
            }
        }

        private void ShowAddCashDialog()
        {
            var list = AtmManager.GetAllTerminals();
            if (list.Count == 0) return;

            string? preSelectAtm = dgvAtmList.SelectedRows.Count > 0 ? dgvAtmList.SelectedRows[0].Cells["MaATM"].Value?.ToString() : null;

            using (Form dlg = new Form())
            {
                dlg.Text = "NẠP TIỀN QUỸ VÀO KHAY MÁY ATM";
                dlg.Size = new Size(460, 310);
                dlg.StartPosition = FormStartPosition.CenterParent;
                dlg.FormBorderStyle = FormBorderStyle.FixedDialog;
                dlg.MaximizeBox = false;
                dlg.MinimizeBox = false;
                dlg.BackColor = Color.FromArgb(17, 24, 39);
                dlg.ForeColor = Color.White;
                dlg.Font = new Font("Segoe UI", 9.5F);

                Label lblAtm = new Label
                {
                    Text = "Chọn Cây ATM cần nạp tiền:",
                    Location = new Point(30, 20),
                    AutoSize = true,
                    ForeColor = Color.FromArgb(148, 163, 184)
                };

                ComboBox cboAtm = new ComboBox
                {
                    Location = new Point(30, 48),
                    Size = new Size(385, 30),
                    DropDownStyle = ComboBoxStyle.DropDownList,
                    BackColor = Color.FromArgb(30, 41, 59),
                    ForeColor = Color.FromArgb(103, 232, 249),
                    Font = new Font("Segoe UI", 10F, FontStyle.Bold)
                };

                foreach (var item in list)
                {
                    cboAtm.Items.Add($"{item.MaATM} - {item.TenTram} (Hiện có: {item.TongTienMat:N0} đ)");
                }

                int selectIdx = 0;
                if (!string.IsNullOrEmpty(preSelectAtm))
                {
                    for (int i = 0; i < list.Count; i++)
                    {
                        if (list[i].MaATM == preSelectAtm) { selectIdx = i; break; }
                    }
                }
                cboAtm.SelectedIndex = selectIdx;

                Label lblAmount = new Label
                {
                    Text = "Chọn Số tiền nạp vào khay máy:",
                    Location = new Point(30, 95),
                    AutoSize = true,
                    ForeColor = Color.FromArgb(148, 163, 184)
                };

                ComboBox cboAmount = new ComboBox
                {
                    Location = new Point(30, 122),
                    Size = new Size(385, 30),
                    DropDownStyle = ComboBoxStyle.DropDownList,
                    BackColor = Color.FromArgb(30, 41, 59),
                    ForeColor = Color.FromArgb(52, 211, 153),
                    Font = new Font("Segoe UI", 10F, FontStyle.Bold)
                };

                cboAmount.Items.Add("20,000,000 VNĐ (+20 Triệu)");
                cboAmount.Items.Add("50,000,000 VNĐ (+50 Triệu)");
                cboAmount.Items.Add("100,000,000 VNĐ (+100 Triệu)");
                cboAmount.Items.Add("200,000,000 VNĐ (+200 Triệu)");
                cboAmount.SelectedIndex = 1; // Mặc định 50M

                Button btnConfirm = new Button
                {
                    Text = "💵 Xác nhận Nạp tiền",
                    Location = new Point(30, 190),
                    Size = new Size(190, 42),
                    BackColor = Color.FromArgb(5, 150, 105),
                    ForeColor = Color.White,
                    FlatStyle = FlatStyle.Flat,
                    Font = new Font("Segoe UI", 10F, FontStyle.Bold),
                    Cursor = Cursors.Hand
                };
                btnConfirm.FlatAppearance.BorderSize = 0;

                Button btnCancel = new Button
                {
                    Text = "Hủy bỏ",
                    Location = new Point(235, 190),
                    Size = new Size(180, 42),
                    BackColor = Color.FromArgb(71, 85, 105),
                    ForeColor = Color.White,
                    FlatStyle = FlatStyle.Flat,
                    Font = new Font("Segoe UI", 10F, FontStyle.Bold),
                    Cursor = Cursors.Hand
                };
                btnCancel.FlatAppearance.BorderSize = 0;

                btnConfirm.Click += (btnS, btnE) =>
                {
                    int selectedAtmIndex = cboAtm.SelectedIndex;
                    if (selectedAtmIndex < 0 || selectedAtmIndex >= list.Count) return;
                    string targetAtmId = list[selectedAtmIndex].MaATM;

                    decimal addAmount = cboAmount.SelectedIndex switch
                    {
                        0 => 20000000m,
                        1 => 50000000m,
                        2 => 100000000m,
                        3 => 200000000m,
                        _ => 50000000m
                    };

                    DatabaseHelper.CapNhatTienMatMayATM(targetAtmId, -addAmount);
                    AtmManager.LoadAtmFromDatabase();
                    AtmManager.Log($"[QUỸ TIỀN MẶT] Đã nạp thêm +{addAmount:N0} VNĐ vào khay tiền cây {targetAtmId}.", "SUCCESS");
                    dlg.DialogResult = DialogResult.OK;
                    dlg.Close();

                    MessageBox.Show($"Đã nạp thêm {addAmount:N0} VNĐ tiền mặt vào cây {targetAtmId} ({list[selectedAtmIndex].TenTram}) thành công!", "Nạp tiền ATM", MessageBoxButtons.OK, MessageBoxIcon.Information);
                };

                btnCancel.Click += (btnS, btnE) => dlg.Close();

                dlg.Controls.AddRange(new Control[] { lblAtm, cboAtm, lblAmount, cboAmount, btnConfirm, btnCancel });
                dlg.ShowDialog(this);
            }
        }

        private void ShowUnlockCardDialog()
        {
            var lockedCards = DatabaseHelper.LayDanhSachTheBiKhoa();
            if (lockedCards.Count == 0)
            {
                MessageBox.Show(
                    "Hiện tại không có thẻ ATM nào đang bị khóa (nhập sai PIN quá 3 lần)!",
                    "Thông báo NOC",
                    MessageBoxButtons.OK,
                    MessageBoxIcon.Information);
                return;
            }

            using (Form dlg = new Form())
            {
                dlg.Text = "MỞ KHÓA THẺ ATM BỊ KHÓA";
                dlg.Size = new Size(490, 270);
                dlg.StartPosition = FormStartPosition.CenterParent;
                dlg.FormBorderStyle = FormBorderStyle.FixedDialog;
                dlg.MaximizeBox = false;
                dlg.MinimizeBox = false;
                dlg.BackColor = Color.FromArgb(255, 248, 251);
                dlg.ForeColor = Color.FromArgb(80, 7, 36);
                dlg.Font = new Font("Segoe UI", 9.5F);

                Label lblCard = new Label
                {
                    Text = $"Chọn thẻ ATM đang bị khóa ({lockedCards.Count} thẻ):",
                    Location = new Point(28, 22),
                    AutoSize = true,
                    Font = new Font("Segoe UI", 9.5F, FontStyle.Bold),
                    ForeColor = Color.FromArgb(157, 23, 77)
                };

                ComboBox cboCards = new ComboBox
                {
                    Location = new Point(28, 50),
                    Size = new Size(418, 30),
                    DropDownStyle = ComboBoxStyle.DropDownList,
                    BackColor = Color.White,
                    ForeColor = Color.FromArgb(80, 7, 36),
                    Font = new Font("Segoe UI", 10F, FontStyle.Bold)
                };

                foreach (var c in lockedCards)
                {
                    cboCards.Items.Add($"{c.SoThe} - {c.HoTen} (STK: {c.SoTaiKhoan} | Sai PIN: {c.SoLanSaiPIN} lần)");
                }
                cboCards.SelectedIndex = 0;

                Label lblNote = new Label
                {
                    Text = "Thao tác này sẽ mở khóa thẻ (IsLocked = 0) và đặt lại số lần nhập sai PIN về 0.",
                    Location = new Point(28, 92),
                    Size = new Size(418, 38),
                    ForeColor = Color.FromArgb(131, 88, 108)
                };

                Button btnConfirm = new Button
                {
                    Text = "XÁC NHẬN MỞ KHÓA",
                    Location = new Point(28, 155),
                    Size = new Size(215, 42),
                    BackColor = Color.FromArgb(5, 150, 105),
                    ForeColor = Color.White,
                    FlatStyle = FlatStyle.Flat,
                    Font = new Font("Segoe UI", 10F, FontStyle.Bold),
                    Cursor = Cursors.Hand
                };
                btnConfirm.FlatAppearance.BorderSize = 0;

                Button btnCancel = new Button
                {
                    Text = "Hủy",
                    Location = new Point(260, 155),
                    Size = new Size(186, 42),
                    BackColor = Color.FromArgb(255, 228, 238),
                    ForeColor = Color.FromArgb(80, 7, 36),
                    FlatStyle = FlatStyle.Flat,
                    Font = new Font("Segoe UI", 10F, FontStyle.Bold),
                    Cursor = Cursors.Hand
                };
                btnCancel.FlatAppearance.BorderSize = 0;

                btnConfirm.Click += (btnS, btnE) =>
                {
                    int idx = cboCards.SelectedIndex;
                    if (idx < 0 || idx >= lockedCards.Count) return;

                    var target = lockedCards[idx];
                    var res = DatabaseHelper.MoKhoaTheATM(target.SoThe);
                    if (res.Success)
                    {
                        AtmManager.Log($"[ADMIN NOC] Đã mở khóa thẻ ATM {target.SoThe} ({target.HoTen} - STK: {target.SoTaiKhoan}) và reset bộ đếm sai PIN.", "SUCCESS");
                        dlg.DialogResult = DialogResult.OK;
                        dlg.Close();
                        MessageBox.Show(res.ThongBao, "Mở khóa thẻ thành công", MessageBoxButtons.OK, MessageBoxIcon.Information);
                    }
                    else
                    {
                        MessageBox.Show(res.ThongBao, "Lỗi mở khóa thẻ", MessageBoxButtons.OK, MessageBoxIcon.Error);
                    }
                };

                btnCancel.Click += (btnS, btnE) => dlg.Close();

                dlg.Controls.AddRange(new Control[] { lblCard, cboCards, lblNote, btnConfirm, btnCancel });
                dlg.ShowDialog(this);
            }
        }

        public void RefreshData()
        {
            var list = AtmManager.GetAllTerminals();

            // Cập nhật thẻ KPI
            int total = list.Count;
            int online = list.Count(x => x.TrangThai == "Online");
            int offline = list.Count(x => x.TrangThai == "Mất kết nối" || x.TrangThai == "Offline");
            int maint = list.Count(x => x.TrangThai == "Bảo trì" || x.TrangThai == "Maintenance");

            lblTotalAtmVal.Text = $"{total} TRẠM";
            lblOnlineVal.Text = $"{online} ONLINE";
            lblOfflineVal.Text = $"{offline} OFFLINE";
            lblMaintenanceVal.Text = $"{maint} BẢO TRÌ";

            // Cập nhật Grid
            string? selectedAtmId = dgvAtmList.SelectedRows.Count > 0 ? dgvAtmList.SelectedRows[0].Cells["MaATM"].Value?.ToString() : null;

            dgvAtmList.Rows.Clear();
            foreach (var atm in list)
            {
                int rowIndex = dgvAtmList.Rows.Add(
                    atm.MaATM,
                    atm.TenTram,
                    atm.ViTri,
                    atm.DisplayStatus,
                    atm.IpAddress,
                    atm.LastSeenText,
                    atm.TongTienMat.ToString("N0") + " đ",
                    atm.TotalTransactions
                );

                var row = dgvAtmList.Rows[rowIndex];

                if (atm.MaATM == selectedAtmId)
                {
                    row.Selected = true;
                }
            }

            // Nếu người dùng chưa bấm chọn dòng nào, bỏ chọn mặc định để không bị bôi sáng dòng 1
            if (selectedAtmId == null)
            {
                dgvAtmList.ClearSelection();
            }
        }

        private void UpdateGridHeartbeats()
        {
            var list = AtmManager.GetAllTerminals();
            foreach (DataGridViewRow row in dgvAtmList.Rows)
            {
                string? maAtm = row.Cells["MaATM"].Value?.ToString();
                var atm = list.FirstOrDefault(x => x.MaATM == maAtm);
                if (atm != null)
                {
                    row.Cells["LastSeen"].Value = atm.LastSeenText;
                    row.Cells["IpAddress"].Value = atm.IpAddress;
                    row.Cells["TongTienMat"].Value = atm.TongTienMat.ToString("N0") + " đ";
                    row.Cells["TotalTrans"].Value = atm.TotalTransactions;
                }
            }
        }

        private void AppendLog(string message, string logType)
        {
            Color logColor = logType switch
            {
                "SUCCESS" => Color.FromArgb(52, 211, 153), // Xanh lá
                "WARN" => Color.FromArgb(251, 191, 36),     // Vàng hổ phách
                "ERROR" => Color.FromArgb(248, 113, 113),   // Đỏ
                _ => Color.FromArgb(203, 213, 225)          // Trắng bạc
            };

            rtbEventLog.SelectionStart = rtbEventLog.TextLength;
            rtbEventLog.SelectionLength = 0;
            rtbEventLog.SelectionColor = logColor;
            rtbEventLog.AppendText(message + Environment.NewLine);
            rtbEventLog.SelectionColor = rtbEventLog.ForeColor;
            rtbEventLog.ScrollToCaret();
        }
    }
}
