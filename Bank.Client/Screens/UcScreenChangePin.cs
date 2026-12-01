using System;
using System.Drawing;
using System.Windows.Forms;

namespace Bank.Client.Screens
{
    public partial class UcScreenChangePin : UserControl
    {
        public UcScreenChangePin()
        {
            InitializeComponent();
            ApplyTheme();
            InitializeEvents();
        }

        private void ApplyTheme()
        {
            this.BackColor = BankTheme.ScreenBg;
            lblChangePinTitle.ForeColor = BankTheme.TitleRose;

            pnlChangePinCard.BackColor = BankTheme.CardBg;
            pnlChangePinCard.BorderStyle = BorderStyle.FixedSingle;

            lblOldPin.ForeColor = BankTheme.DarkInk;
            lblNewPin.ForeColor = BankTheme.DarkInk;
            lblConfirmNewPin.ForeColor = BankTheme.DarkInk;

            BankTheme.StyleInputWrapper(pnlOldPinWrapper, txtOldPin, BankTheme.PrimaryHover);
            BankTheme.StyleInputWrapper(pnlNewPinWrapper, txtNewPin, BankTheme.PrimaryHover);
            BankTheme.StyleInputWrapper(pnlConfirmPinWrapper, txtConfirmNewPin, BankTheme.PrimaryHover);

            btnChangePinBack.Text = "HỦY BỎ";
            BankTheme.StyleSecondaryButton(btnChangePinBack);
            BankTheme.StylePrimaryButton(btnChangePinConfirm);
        }

        private void InitializeEvents()
        {
            // Focus để bàn phím số PinPad gõ được
            txtOldPin.Enter += (s, e) => AtmSession.SetActiveInput(txtOldPin);
            txtNewPin.Enter += (s, e) => AtmSession.SetActiveInput(txtNewPin);
            txtConfirmNewPin.Enter += (s, e) => AtmSession.SetActiveInput(txtConfirmNewPin);

            // Click vào khung viền tự động focus vào ô nhập
            pnlOldPinWrapper.Click += (s, e) => txtOldPin.Focus();
            pnlNewPinWrapper.Click += (s, e) => txtNewPin.Focus();
            pnlConfirmPinWrapper.Click += (s, e) => txtConfirmNewPin.Focus();

            // Phím Enter chuyển ô và xác nhận
            txtOldPin.KeyDown += (s, e) =>
            {
                if (e.KeyCode == Keys.Enter)
                {
                    e.SuppressKeyPress = true;
                    txtNewPin.Focus();
                }
            };
            txtNewPin.KeyDown += (s, e) =>
            {
                if (e.KeyCode == Keys.Enter)
                {
                    e.SuppressKeyPress = true;
                    txtConfirmNewPin.Focus();
                }
            };
            txtConfirmNewPin.KeyDown += (s, e) =>
            {
                if (e.KeyCode == Keys.Enter)
                {
                    e.SuppressKeyPress = true;
                    btnChangePinConfirm_Click(btnChangePinConfirm, EventArgs.Empty);
                }
            };

            // Nút bấm
            btnChangePinBack.Click += (s, e) => Form1.Instance.ShowScreen(new UcScreenMenu());
            btnChangePinConfirm.Click += btnChangePinConfirm_Click;

            // Nút con mắt ẩn/hiện mã PIN vẽ bằng Vector GDI+ (chống lỗi ô vuông trên Windows)
            BankTheme.AttachEyeToggle(btnToggleOldPin, txtOldPin);
            BankTheme.AttachEyeToggle(btnToggleNewPin, txtNewPin);
            BankTheme.AttachEyeToggle(btnToggleConfirmPin, txtConfirmNewPin);

            // Căn giữa card khi resize / maximize
            this.Resize += (s, e) => CenterChangePinCard();
            this.ParentChanged += (s, e) => CenterChangePinCard();
            this.Load += (s, e) =>
            {
                AtmSession.SetActiveInput(txtOldPin);
                CenterChangePinCard();
            };
        }

        private void CenterChangePinCard()
        {
            BankTheme.CenterControl(pnlChangePinCard, 56, 0);
        }

        private void btnChangePinConfirm_Click(object? sender, EventArgs e)
        {
            string oldPin = txtOldPin.Text.Trim();
            string newPin = txtNewPin.Text.Trim();
            string confirmPin = txtConfirmNewPin.Text.Trim();

            if (string.IsNullOrEmpty(oldPin))
            {
                MessageBox.Show("Vui lòng nhập mã PIN hiện tại!", "Thông báo", MessageBoxButtons.OK, MessageBoxIcon.Warning);
                return;
            }

            if (newPin.Length != 6 || !decimal.TryParse(newPin, out _))
            {
                MessageBox.Show("Mã PIN mới phải gồm đúng 6 chữ số!", "Lỗi đổi PIN", MessageBoxButtons.OK, MessageBoxIcon.Warning);
                return;
            }

            if (newPin != confirmPin)
            {
                MessageBox.Show("Xác nhận mã PIN mới không trùng khớp!", "Lỗi đổi PIN", MessageBoxButtons.OK, MessageBoxIcon.Warning);
                return;
            }

            if (oldPin == newPin)
            {
                MessageBox.Show("Mã PIN mới không được trùng với mã PIN hiện tại!", "Lỗi đổi PIN", MessageBoxButtons.OK, MessageBoxIcon.Warning);
                return;
            }

            // Gửi lệnh Socket TCP lên Server để cập nhật SQL Server
            string response = AtmClientSocket.SendCommand($"CHANGE_PIN|{AtmSession.CurrentCard}|{oldPin}|{newPin}");
            string[] parts = response.Split('|');

            if (parts[0] == "CHANGE_PIN_SUCCESS")
            {
                MessageBox.Show("ĐỔI MÃ PIN THÀNH CÔNG!\n\nQuý khách vui lòng ghi nhớ mã PIN mới để đăng nhập cho các lần giao dịch tiếp theo.", 
                    "Bảo mật EPU Bank", MessageBoxButtons.OK, MessageBoxIcon.Information);

                txtOldPin.Text = "";
                txtNewPin.Text = "";
                txtConfirmNewPin.Text = "";
                Form1.Instance.ShowScreen(new UcScreenMenu());
            }
            else
            {
                string errorMsg = parts.Length >= 2 ? parts[1] : "Đổi mã PIN thất bại!";
                MessageBox.Show($"ĐỔI PIN THẤT BẠI!\n\nLý do: {errorMsg}", "Lỗi đổi PIN", MessageBoxButtons.OK, MessageBoxIcon.Error);
            }
        }
    }
}
