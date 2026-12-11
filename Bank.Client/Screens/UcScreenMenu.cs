using System;
using System.Drawing;
using System.Windows.Forms;

namespace Bank.Client.Screens
{
    public partial class UcScreenMenu : UserControl
    {
        public UcScreenMenu()
        {
            InitializeComponent();
            ApplyTheme();
            InitializeEvents();
            LoadUserData();
        }

        private void ApplyTheme()
        {
            this.BackColor = BankTheme.ScreenBg;
            pnlUserBanner.BackColor = BankTheme.Bezel;
            lblWelcomeUser.ForeColor = BankTheme.TitleRose;
            lblUserAccount.ForeColor = BankTheme.DarkInk;
            lblBalanceLabel.ForeColor = BankTheme.TitleRose;
            lblUserBalance.ForeColor = BankTheme.PrimaryHover;

            tblMenuGrid.BackColor = BankTheme.ScreenBg;
            tblMenuGrid.Padding = new Padding(48, 28, 48, 28);

            Button[] tiles = { btnMenuWithdraw, btnMenuTransfer, btnMenuChangePin, btnMenuHistory };
            foreach (var tile in tiles)
            {
                BankTheme.StyleTileButton(tile);
                tile.TextAlign = ContentAlignment.MiddleCenter;
            }

            pnlMenuFooter.BackColor = BankTheme.Bezel;
            lblStationInfo.ForeColor = BankTheme.TitleRose;
            BankTheme.StyleDangerButton(btnMenuLogout);
        }

        private void InitializeEvents()
        {
            // Các nút chức năng
            btnMenuWithdraw.Click += (s, e) => Form1.Instance.ShowScreen(new UcScreenWithdraw());
            btnMenuTransfer.Click += (s, e) => Form1.Instance.ShowScreen(new UcScreenTransfer());
            btnMenuChangePin.Click += (s, e) => Form1.Instance.ShowScreen(new UcScreenChangePin());
            btnMenuHistory.Click += (s, e) => Form1.Instance.ShowScreen(new UcScreenHistory());
            btnMenuLogout.Click += btnMenuLogout_Click;

            // Tự động căn chỉnh nhãn Số Dư Khả Dụng và giữ lưới menu cân đối khi phóng to / thu nhỏ
            pnlUserBanner.Resize += (s, e) => AlignBalanceToRight();
            this.Resize += (s, e) => CenterMenuLayout();
            this.Load += (s, e) =>
            {
                AlignBalanceToRight();
                CenterMenuLayout();
            };
        }

        private void CenterMenuLayout()
        {
            int availW = Math.Max(400, this.ClientSize.Width);
            int availH = Math.Max(300, this.ClientSize.Height - pnlUserBanner.Height - pnlMenuFooter.Height);
            int padX = Math.Max(48, (availW - 760) / 2);
            int padY = Math.Max(28, (availH - 420) / 2);
            tblMenuGrid.Padding = new Padding(padX, padY, padX, padY);
        }

        private void AlignBalanceToRight()
        {
            if (pnlUserBanner.ClientSize.Width > 0)
            {
                lblBalanceLabel.Left = pnlUserBanner.ClientSize.Width - lblBalanceLabel.Width - 30;
                lblUserBalance.Left = pnlUserBanner.ClientSize.Width - lblUserBalance.Width - 30;
            }
        }

        public void LoadUserData()
        {
            lblWelcomeUser.Text = "XIN CHÀO CHỦ THẺ:";
            lblUserAccount.Text = $"{AtmSession.CurrentName.ToUpper()} (STK: {AtmSession.CurrentAccount})";
            lblUserBalance.Text = $"{AtmSession.CurrentBalance:N0} VNĐ";
            AlignBalanceToRight();
        }

        private void btnMenuLogout_Click(object? sender, EventArgs e)
        {
            DialogResult dr = MessageBox.Show("Quý khách có chắc muốn kết thúc phiên giao dịch và nhận lại thẻ?", 
                "Xác nhận trả thẻ", MessageBoxButtons.YesNo, MessageBoxIcon.Question);

            if (dr == DialogResult.Yes)
            {
                AtmSession.Clear();
                Form1.Instance.ShowScreen(new UcScreenLogin());
            }
        }
    }
}
