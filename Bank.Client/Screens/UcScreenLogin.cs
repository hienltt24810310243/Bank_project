using System;
using System.Drawing;
using System.IO;
using System.Reflection;
using System.Windows.Forms;

namespace Bank.Client.Screens
{
    public partial class UcScreenLogin : UserControl
    {
        public UcScreenLogin()
        {
            InitializeComponent();
            LoadBankLogo();
            ApplyTheme();
            InitializeEvents();
        }

        private void LoadBankLogo()
        {
            try
            {
                Assembly asm = Assembly.GetExecutingAssembly();
                using Stream? stream = asm.GetManifestResourceStream("Bank.Client.Resources.epu_bank_logo.png");
                if (stream != null)
                {
                    picLogo.Image = Image.FromStream(stream);
                    picLogo.Visible = true;
                    lblScreen1Title.Visible = false;
                    return;
                }
            }
            catch
            {
                // Fallback to text title below if logo fails to load
            }

            picLogo.Visible = false;
            lblScreen1Title.Visible = true;
        }

        private void ApplyTheme()
        {
            this.BackColor = BankTheme.ScreenBg;
            pnlLoginCard.BackColor = BankTheme.CardBg;
            pnlLoginCard.BorderStyle = BorderStyle.FixedSingle;

            lblScreen1Title.ForeColor = BankTheme.TitleRose;
            lblScreen1Title.TextAlign = ContentAlignment.MiddleCenter;
            lblScreen1Subtitle.ForeColor = BankTheme.MutedInk;
            lblScreen1Subtitle.TextAlign = ContentAlignment.MiddleCenter;

            lblCardNumber.ForeColor = BankTheme.DarkInk;
            lblPin.ForeColor = BankTheme.DarkInk;

            BankTheme.StyleStandaloneInput(txtCardNumber, BankTheme.PrimaryHover);
            txtCardNumber.TextAlign = HorizontalAlignment.Center;
            BankTheme.StyleInputWrapper(pnlPinWrapper, txtPin, BankTheme.PrimaryHover);

            lblWarning.ForeColor = BankTheme.TitleRose;
            lblWarning.TextAlign = ContentAlignment.MiddleCenter;
            lblWarning.Text = "Lưu ý: Nhập sai 3 lần thẻ sẽ tự động bị khóa";

            BankTheme.StylePrimaryButton(btnLogin);
            BankTheme.StyleDangerButton(btnCancelLogin);

            pnlScreen1Footer.BackColor = BankTheme.Bezel;
            lblHotline.ForeColor = BankTheme.MutedInk;
            lblVersion.ForeColor = BankTheme.MutedInk;
        }

        private void InitializeEvents()
        {
            // Focus vào ô nhập liệu để bàn phím số ATM gõ được
            txtCardNumber.Enter += (s, e) => AtmSession.SetActiveInput(txtCardNumber);
            txtPin.Enter += (s, e) => AtmSession.SetActiveInput(txtPin);
            pnlPinWrapper.Click += (s, e) => txtPin.Focus();

            // Xử lý phím Enter trên bàn phím máy tính
            txtCardNumber.KeyDown += (s, e) =>
            {
                if (e.KeyCode == Keys.Enter)
                {
                    e.SuppressKeyPress = true;
                    txtPin.Focus();
                }
            };
            txtPin.KeyDown += (s, e) =>
            {
                if (e.KeyCode == Keys.Enter)
                {
                    e.SuppressKeyPress = true;
                    PerformLogin();
                }
            };

            // Nút đăng nhập & Hủy bỏ
            btnLogin.Click += btnLogin_Click;
            btnCancelLogin.Click += btnCancelLogin_Click;

            // Nút con mắt ẩn/hiện mã PIN vẽ bằng Vector GDI+ (không bao giờ lỗi ô vuông)
            BankTheme.AttachEyeToggle(btnToggleLoginPin, txtPin);

            // Tự động căn giữa khung đăng nhập khi kích thước thay đổi (High-DPI / Maximize)
            this.Resize += (s, e) => CenterLoginCard();
            this.ParentChanged += (s, e) => CenterLoginCard();
            this.Load += (s, e) =>
            {
                AtmSession.SetActiveInput(txtCardNumber);
                CenterLoginCard();
            };
        }

        private void CenterLoginCard()
        {
            BankTheme.CenterControl(pnlLoginCard, 20, pnlScreen1Footer.Height);
        }

        public void PerformLogin()
        {
            btnLogin_Click(btnLogin, EventArgs.Empty);
        }

        private void btnLogin_Click(object? sender, EventArgs e)
        {
            string soThe = txtCardNumber.Text.Trim();
            string pin = txtPin.Text.Trim();

            if (string.IsNullOrEmpty(soThe) || string.IsNullOrEmpty(pin))
            {
                MessageBox.Show("Vui lòng nhập đầy đủ Số thẻ và Mã PIN!", "Thông báo ATM", MessageBoxButtons.OK, MessageBoxIcon.Warning);
                return;
            }

            lblWarning.Text = "Đang xác thực thẻ với Core Banking Server...";
            lblWarning.ForeColor = BankTheme.WarningAmber;
            Application.DoEvents();

            // Gửi lệnh Socket TCP lên Server kèm mã trạm ATM
            string response = AtmClientSocket.SendCommand($"LOGIN|{soThe}|{pin}|{AtmSession.CurrentAtmId}");
            string[] parts = response.Split('|');

            if (parts[0] == "LOGIN_SUCCESS")
            {
                // Lưu dữ liệu tài khoản vào phiên làm việc
                AtmSession.CurrentCard = soThe;
                AtmSession.CurrentName = parts.Length > 1 ? parts[1] : "Nguyễn Văn An";
                AtmSession.CurrentBalance = parts.Length > 2 && decimal.TryParse(parts[2], out decimal bal) ? bal : 8500000;
                AtmSession.CurrentAccount = parts.Length > 3 ? parts[3] : "1001";

                // Chuyển sang Màn hình Menu Chính (Screen 2)
                Form1.Instance.ShowScreen(new UcScreenMenu());
            }
            else
            {
                string errMsg = parts.Length > 1 ? parts[1] : response;
                lblWarning.Text = errMsg;
                lblWarning.ForeColor = BankTheme.DangerRose;
                MessageBox.Show(errMsg, "Lỗi đăng nhập ATM", MessageBoxButtons.OK, MessageBoxIcon.Error);
            }
        }

        private void btnCancelLogin_Click(object? sender, EventArgs e)
        {
            txtCardNumber.Text = "";
            txtPin.Text = "";
            lblWarning.Text = "Quý khách đã hủy thao tác đút thẻ.";
            lblWarning.ForeColor = BankTheme.WarningAmber;
        }

        public void LoadSampleCard(string card, string pin, string name)
        {
            txtCardNumber.Text = card;
            txtPin.Text = pin;
            lblWarning.Text = $"Đã nạp Thẻ mẫu: {name}";
            lblWarning.ForeColor = BankTheme.PrimaryHover;
        }
    }
}
