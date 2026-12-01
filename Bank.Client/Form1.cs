using System;
using System.Drawing;
using System.Windows.Forms;
using Bank.Client.Screens;

namespace Bank.Client
{
    public partial class Form1 : Form
    {
        // Cho phép các UserControl bên trong dễ dàng gọi Form1 để chuyển màn hình
        public static Form1 Instance { get; private set; } = null!;

        public Form1()
        {
            InitializeComponent();
            Instance = this;
            ApplyKioskTheme();
            InitializeKeypadEvents();
            InitializeAtmSelector();
            InitializeHeartbeat();

            // Khởi động vào màn hình Đăng nhập đầu tiên
            ShowScreen(new UcScreenLogin());
        }

        private void ApplyKioskTheme()
        {
            this.BackColor = BankTheme.Bezel;
            pnlKioskBezel.BackColor = BankTheme.Bezel;
            pnlKioskHeader.BackColor = BankTheme.Bezel;
            pnlScreenContainer.BackColor = BankTheme.ScreenBg;
            pnlHardwareKeypad.BackColor = BankTheme.Bezel;

            lblKioskTitle.ForeColor = BankTheme.MutedInk;
            lblServerConfig.ForeColor = BankTheme.MutedInk;
            lblKeypadHeader.ForeColor = BankTheme.TitleRose;

            cboAtmTerminal.BackColor = BankTheme.CardBg;
            cboAtmTerminal.ForeColor = BankTheme.DarkInk;

            txtServerIp.BackColor = BankTheme.CardBg;
            txtServerIp.ForeColor = BankTheme.PrimaryHover;
            txtServerPort.BackColor = BankTheme.CardBg;
            txtServerPort.ForeColor = BankTheme.PrimaryHover;

            pnlCardSlot.BackColor = BankTheme.CardBg;
            lblCardSlot.ForeColor = BankTheme.MutedInk;
            lblCardSlot.Text = "=== KHE CẮM THẺ ATM ===";

            pnlCashTray.BackColor = BankTheme.CardBg;
            lblCashTray.ForeColor = BankTheme.PrimaryHover;
            lblCashTray.Text = "KHAY NHẢ TIỀN MẶT";

            Button[] numKeys = { btnKey0, btnKey1, btnKey2, btnKey3, btnKey4, btnKey5, btnKey6, btnKey7, btnKey8, btnKey9 };
            foreach (var k in numKeys)
            {
                BankTheme.StyleTileButton(k);
                k.Font = new Font("Segoe UI", 14F, FontStyle.Bold);
            }

            btnKeyClear.FlatStyle = FlatStyle.Flat;
            btnKeyClear.FlatAppearance.BorderSize = 1;
            btnKeyClear.FlatAppearance.BorderColor = BankTheme.BorderPink;
            btnKeyClear.FlatAppearance.MouseOverBackColor = Color.FromArgb(253, 224, 71);
            btnKeyClear.BackColor = BankTheme.ClearYellow;
            btnKeyClear.ForeColor = BankTheme.DarkInk;
            btnKeyClear.Cursor = Cursors.Hand;
            btnKeyClear.UseVisualStyleBackColor = false;

            BankTheme.StylePrimaryButton(btnKeyEnter);
        }

        private void InitializeAtmSelector()
        {
            cboAtmTerminal.SelectedIndex = 0;
            AtmSession.CurrentAtmId = "ATM01";
            AtmSession.CurrentAtmName = "ATM ĐH Điện Lực (EPU)";

            cboAtmTerminal.SelectedIndexChanged += (s, e) =>
            {
                string selected = cboAtmTerminal.SelectedItem?.ToString() ?? "ATM01";
                if (selected.StartsWith("ATM01"))
                {
                    AtmSession.CurrentAtmId = "ATM01";
                    AtmSession.CurrentAtmName = "ATM ĐH Điện Lực (EPU)";
                    AtmSession.CurrentAtmLocation = "235 Hoàng Quốc Việt, Cầu Giấy, Hà Nội";
                }
                else if (selected.StartsWith("ATM02"))
                {
                    AtmSession.CurrentAtmId = "ATM02";
                    AtmSession.CurrentAtmName = "ATM Chi nhánh Đống Đa";
                    AtmSession.CurrentAtmLocation = "100 Tây Sơn, Đống Đa, Hà Nội";
                }
                else
                {
                    AtmSession.CurrentAtmId = "ATM03";
                    AtmSession.CurrentAtmName = "ATM Chi nhánh Hà Đông";
                    AtmSession.CurrentAtmLocation = "10 Trần Phú, Hà Đông, Hà Nội";
                }

                // Gửi thông báo đăng ký trạm tới Server ngay khi đổi máy
                Task.Run(() => AtmClientSocket.RegisterAtm(AtmSession.CurrentAtmId, AtmSession.CurrentAtmName));
            };
        }

        private System.Windows.Forms.Timer? _heartbeatTimer;

        private void InitializeHeartbeat()
        {
            // Đăng ký lần đầu khi bật ứng dụng
            Task.Run(() => AtmClientSocket.RegisterAtm(AtmSession.CurrentAtmId, AtmSession.CurrentAtmName));

            // Timer gửi nhịp tim mỗi 4 giây
            _heartbeatTimer = new System.Windows.Forms.Timer { Interval = 4000 };
            _heartbeatTimer.Tick += async (s, e) =>
            {
                await Task.Run(() =>
                {
                    var (connected, isMaintenance) = AtmClientSocket.SendHeartbeat(AtmSession.CurrentAtmId);
                    if (this.IsHandleCreated && !this.IsDisposed)
                    {
                        this.BeginInvoke(new Action(() =>
                        {
                            if (connected)
                            {
                                AtmSession.IsMaintenance = isMaintenance;
                                if (isMaintenance)
                                {
                                    lblStatusBadge.Text = "STATUS: BẢO TRÌ";
                                    lblStatusBadge.BackColor = Color.FromArgb(254, 243, 199);
                                    lblStatusBadge.ForeColor = BankTheme.WarningAmber;
                                }
                                else
                                {
                                    lblStatusBadge.Text = "STATUS: CONNECTED";
                                    lblStatusBadge.BackColor = BankTheme.SuccessBg;
                                    lblStatusBadge.ForeColor = BankTheme.SuccessGreen;
                                }
                            }
                            else
                            {
                                lblStatusBadge.Text = "DISCONNECTED (Retry...)";
                                lblStatusBadge.BackColor = BankTheme.DangerBg;
                                lblStatusBadge.ForeColor = BankTheme.DangerRose;
                            }
                        }));
                    }
                });
            };
            _heartbeatTimer.Start();
        }

        // ====================================================================
        // ĐIỀU HƯỚNG MÀN HÌNH CHUYỂN ĐỔI (CHUYÊN NGHIỆP QUA USERCONTROL)
        // ====================================================================
        public void ShowScreen(UserControl uc)
        {
            pnlScreenContainer.Controls.Clear();
            uc.Dock = DockStyle.Fill;
            pnlScreenContainer.Controls.Add(uc);
            uc.BringToFront();

            // Màn hình Đăng nhập (Login): Hiện bàn phím số phần cứng PinPad bên phải
            // Các màn hình Menu / Giao dịch: Tự động bung rộng toàn bộ Kiosk
            pnlHardwareKeypad.Visible = (uc is UcScreenLogin);

            // Đồng bộ cấu hình IP & Port socket
            SyncSocketConfig();
        }

        public void SyncSocketConfig()
        {
            AtmClientSocket.ServerIp = txtServerIp.Text.Trim();
            if (int.TryParse(txtServerPort.Text.Trim(), out int port))
            {
                AtmClientSocket.ServerPort = port;
            }
        }

        // ====================================================================
        // GẮN SỰ KIỆN BÀN PHÍM SỐ CÂY ATM (HARDWARE PINPAD)
        // ====================================================================
        private void InitializeKeypadEvents()
        {
            // 10 phím số 0 - 9
            btnKey1.Click += KeypadNumber_Click;
            btnKey2.Click += KeypadNumber_Click;
            btnKey3.Click += KeypadNumber_Click;
            btnKey4.Click += KeypadNumber_Click;
            btnKey5.Click += KeypadNumber_Click;
            btnKey6.Click += KeypadNumber_Click;
            btnKey7.Click += KeypadNumber_Click;
            btnKey8.Click += KeypadNumber_Click;
            btnKey9.Click += KeypadNumber_Click;
            btnKey0.Click += KeypadNumber_Click;

            // Phím CLEAR (Xóa ký tự cuối)
            btnKeyClear.Click += btnKeyClear_Click;

            // Phím ENTER (Gửi xác nhận)
            btnKeyEnter.Click += btnKeyEnter_Click;

            // Khe cắm thẻ ATM
            pnlCardSlot.Click += pnlCardSlot_Click;
            lblCardSlot.Click += pnlCardSlot_Click;

            // Thay đổi cấu hình Server
            txtServerIp.TextChanged += (s, e) => SyncSocketConfig();
            txtServerPort.TextChanged += (s, e) => SyncSocketConfig();
        }

        private void KeypadNumber_Click(object? sender, EventArgs e)
        {
            if (sender is Button btn && AtmSession.ActiveInput != null)
            {
                AtmSession.ActiveInput.Text += btn.Text;
                AtmSession.ActiveInput.SelectionStart = AtmSession.ActiveInput.Text.Length;
            }
        }

        private void btnKeyClear_Click(object? sender, EventArgs e)
        {
            if (AtmSession.ActiveInput != null && AtmSession.ActiveInput.Text.Length > 0)
            {
                AtmSession.ActiveInput.Text = AtmSession.ActiveInput.Text.Substring(0, AtmSession.ActiveInput.Text.Length - 1);
                AtmSession.ActiveInput.SelectionStart = AtmSession.ActiveInput.Text.Length;
            }
        }

        private void btnKeyEnter_Click(object? sender, EventArgs e)
        {
            // Bấm ENTER trên bàn phím cứng kích hoạt nút xác nhận tương ứng
            if (pnlScreenContainer.Controls.Count > 0)
            {
                var currentUc = pnlScreenContainer.Controls[0];
                if (currentUc is UcScreenLogin login)
                {
                    login.PerformLogin();
                }
            }
        }

        public void NotifyCashDispensed(decimal amount)
        {
            lblCashTray.Text = $"VUI LÒNG NHẬN {amount:N0} VNĐ";
            lblCashTray.ForeColor = BankTheme.SuccessGreen;
            pnlCashTray.BackColor = BankTheme.SuccessBg;
        }

        private void pnlCardSlot_Click(object? sender, EventArgs e)
        {
            if (pnlScreenContainer.Controls.Count > 0 && pnlScreenContainer.Controls[0] is UcScreenLogin login)
            {
                if (login.txtCardNumber.Text == "9704000000001001" || login.txtCardNumber.Text == "1001")
                {
                    login.LoadSampleCard("9704000000001002", "654321", "Trần Thị Bình");
                }
                else
                {
                    login.LoadSampleCard("9704000000001001", "123456", "Nguyễn Văn An");
                }
            }
        }
    }
}
