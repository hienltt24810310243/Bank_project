using System;
using System.Drawing;
using System.Drawing.Drawing2D;
using System.Windows.Forms;
using Bank.Common;

namespace Bank.Server
{
    public class FormAdminLogin : Form
    {
        private static readonly Color ColorBgLight = Color.FromArgb(255, 248, 251);
        private static readonly Color ColorHeaderPink = Color.FromArgb(255, 228, 238);
        private static readonly Color ColorBorderPink = Color.FromArgb(249, 168, 212);
        private static readonly Color ColorTitleRose = Color.FromArgb(157, 23, 77);
        private static readonly Color ColorPrimaryPink = Color.FromArgb(236, 72, 153);
        private static readonly Color ColorPrimaryHover = Color.FromArgb(219, 39, 119);
        private static readonly Color ColorDangerRose = Color.FromArgb(244, 63, 94);
        private static readonly Color ColorDarkInk = Color.FromArgb(80, 7, 36);
        private static readonly Color ColorMutedInk = Color.FromArgb(131, 88, 108);

        private readonly TextBox txtAdminId;
        private readonly TextBox txtPassword;
        private readonly Button btnTogglePass;
        private readonly Label lblWarning;
        private readonly Button btnLogin;
        private readonly Button btnCancel;
        private bool _showPassword = false;

        public DatabaseHelper.AdminLoginResult? LoggedInAdmin { get; private set; }

        public FormAdminLogin()
        {
            Text = "EPU BANK - ĐĂNG NHẬP QUẢN TRỊ VIÊN NOC";
            Size = new Size(510, 390);
            StartPosition = FormStartPosition.CenterScreen;
            FormBorderStyle = FormBorderStyle.FixedDialog;
            MaximizeBox = false;
            MinimizeBox = false;
            BackColor = ColorBgLight;
            Font = new Font("Segoe UI", 9.5F);

            // Header Panel
            Panel pnlHeader = new Panel
            {
                Dock = DockStyle.Top,
                Height = 82,
                BackColor = ColorHeaderPink,
                Padding = new Padding(24, 16, 24, 12)
            };
            pnlHeader.Paint += (s, e) =>
            {
                using Pen pen = new Pen(ColorBorderPink, 2);
                e.Graphics.DrawLine(pen, 0, pnlHeader.Height - 1, pnlHeader.Width, pnlHeader.Height - 1);
            };

            Label lblTitle = new Label
            {
                Text = "EPU BANK NOC • ĐĂNG NHẬP QUẢN TRỊ VIÊN",
                Font = new Font("Segoe UI", 13F, FontStyle.Bold),
                ForeColor = ColorPrimaryHover,
                AutoSize = true,
                Location = new Point(24, 16)
            };

            Label lblSubtitle = new Label
            {
                Text = "Xác thực nhân viên quản trị trước khi truy cập Trung tâm Giám sát",
                Font = new Font("Segoe UI", 9.2F),
                ForeColor = ColorMutedInk,
                AutoSize = true,
                Location = new Point(24, 46)
            };

            pnlHeader.Controls.Add(lblTitle);
            pnlHeader.Controls.Add(lblSubtitle);
            Controls.Add(pnlHeader);

            // Body controls
            Label lblId = new Label
            {
                Text = "MÃ NHÂN VIÊN / TÊN ĐĂNG NHẬP:",
                Font = new Font("Segoe UI", 9.5F, FontStyle.Bold),
                ForeColor = ColorDarkInk,
                AutoSize = true,
                Location = new Point(32, 102)
            };

            txtAdminId = new TextBox
            {
                Font = new Font("Segoe UI", 12F, FontStyle.Bold),
                ForeColor = ColorDarkInk,
                BackColor = Color.White,
                BorderStyle = BorderStyle.FixedSingle,
                Location = new Point(32, 126),
                Size = new Size(430, 32)
            };

            Label lblPass = new Label
            {
                Text = "MẬT KHẨU QUẢN TRỊ:",
                Font = new Font("Segoe UI", 9.5F, FontStyle.Bold),
                ForeColor = ColorDarkInk,
                AutoSize = true,
                Location = new Point(32, 174)
            };

            txtPassword = new TextBox
            {
                Font = new Font("Segoe UI", 12F, FontStyle.Bold),
                ForeColor = ColorDarkInk,
                BackColor = Color.White,
                BorderStyle = BorderStyle.FixedSingle,
                UseSystemPasswordChar = true,
                Location = new Point(32, 198),
                Size = new Size(376, 32)
            };

            btnTogglePass = new Button
            {
                Location = new Point(414, 198),
                Size = new Size(48, 32),
                BackColor = Color.White,
                FlatStyle = FlatStyle.Flat,
                Cursor = Cursors.Hand
            };
            btnTogglePass.FlatAppearance.BorderColor = ColorBorderPink;
            btnTogglePass.FlatAppearance.BorderSize = 1;
            btnTogglePass.Paint += PaintEyeIcon;
            btnTogglePass.Click += (s, e) =>
            {
                _showPassword = !_showPassword;
                txtPassword.UseSystemPasswordChar = !_showPassword;
                btnTogglePass.Invalidate();
            };

            lblWarning = new Label
            {
                Text = "(!) Lưu ý: Nhập sai mật khẩu quá 3 lần sẽ khóa tài khoản quản trị.",
                Font = new Font("Segoe UI", 9F, FontStyle.Bold),
                ForeColor = Color.FromArgb(225, 29, 72),
                Location = new Point(32, 242),
                Size = new Size(430, 38)
            };

            // Footer panel
            Panel pnlFooter = new Panel
            {
                Dock = DockStyle.Bottom,
                Height = 62,
                BackColor = ColorHeaderPink
            };
            pnlFooter.Paint += (s, e) =>
            {
                using Pen pen = new Pen(ColorBorderPink, 1);
                e.Graphics.DrawLine(pen, 0, 0, pnlFooter.Width, 0);
            };

            btnCancel = new Button
            {
                Text = "THOÁT",
                Font = new Font("Segoe UI", 9.5F, FontStyle.Bold),
                BackColor = ColorDangerRose,
                ForeColor = Color.White,
                FlatStyle = FlatStyle.Flat,
                Cursor = Cursors.Hand,
                Size = new Size(115, 38),
                Location = new Point(195, 12),
                DialogResult = DialogResult.Cancel
            };
            btnCancel.FlatAppearance.BorderSize = 0;

            btnLogin = new Button
            {
                Text = "ĐĂNG NHẬP NOC",
                Font = new Font("Segoe UI", 9.5F, FontStyle.Bold),
                BackColor = ColorPrimaryPink,
                ForeColor = Color.White,
                FlatStyle = FlatStyle.Flat,
                Cursor = Cursors.Hand,
                Size = new Size(146, 38),
                Location = new Point(318, 12)
            };
            btnLogin.FlatAppearance.BorderSize = 0;
            btnLogin.FlatAppearance.MouseOverBackColor = ColorPrimaryHover;
            btnLogin.Click += (s, e) => AttemptAdminLogin();

            pnlFooter.Controls.Add(btnCancel);
            pnlFooter.Controls.Add(btnLogin);

            Controls.Add(lblId);
            Controls.Add(txtAdminId);
            Controls.Add(lblPass);
            Controls.Add(txtPassword);
            Controls.Add(btnTogglePass);
            Controls.Add(lblWarning);
            Controls.Add(pnlFooter);

            AcceptButton = btnLogin;
            CancelButton = btnCancel;

            Shown += (s, e) => txtAdminId.Focus();
        }

        private void AttemptAdminLogin()
        {
            string maNV = txtAdminId.Text.Trim();
            string matKhau = txtPassword.Text;

            var result = DatabaseHelper.KiemTraDangNhapAdmin(maNV, matKhau);
            if (result.ThanhCong)
            {
                LoggedInAdmin = result;
                DialogResult = DialogResult.OK;
                Close();
                return;
            }

            lblWarning.Text = "(!) " + result.ThongBao;
            if (result.IsLocked)
            {
                MessageBox.Show(result.ThongBao, "Tài khoản quản trị bị khóa",
                    MessageBoxButtons.OK, MessageBoxIcon.Error);
            }
            txtPassword.Clear();
            txtPassword.Focus();
        }

        private void PaintEyeIcon(object? sender, PaintEventArgs e)
        {
            Graphics g = e.Graphics;
            g.SmoothingMode = SmoothingMode.AntiAlias;
            int cx = btnTogglePass.Width / 2;
            int cy = btnTogglePass.Height / 2;

            using Pen pen = new Pen(ColorTitleRose, 1.8F);
            g.DrawArc(pen, cx - 10, cy - 6, 20, 12, 0, 180);
            g.DrawArc(pen, cx - 10, cy - 6, 20, 12, 180, 180);
            using Brush brush = new SolidBrush(ColorTitleRose);
            g.FillEllipse(brush, cx - 2.5F, cy - 2.5F, 5, 5);
            if (!_showPassword)
            {
                g.DrawLine(pen, cx - 9, cy + 7, cx + 9, cy - 7);
            }
        }
    }
}
