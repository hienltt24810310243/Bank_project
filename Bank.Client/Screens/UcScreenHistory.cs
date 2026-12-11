using System;
using System.Collections.Generic;
using System.Drawing;
using System.Windows.Forms;

namespace Bank.Client.Screens
{
    public partial class UcScreenHistory : UserControl
    {
        private readonly List<TransactionItem> _displayedTransactions = new();

        public UcScreenHistory()
        {
            InitializeComponent();
            ApplyTheme();
            InitializeEvents();
            LoadHistoryData();
        }

        private void ApplyTheme()
        {
            this.BackColor = BankTheme.ScreenBg;
            lblHistoryTitle.ForeColor = BankTheme.TitleRose;
            lblHistoryAcc.ForeColor = BankTheme.MutedInk;

            lblFilter.ForeColor = BankTheme.DarkInk;
            cboFilterType.BackColor = BankTheme.CardBg;
            cboFilterType.ForeColor = BankTheme.DarkInk;
            cboFilterType.SelectedIndex = 0;

            lblSelectCount.ForeColor = BankTheme.PrimaryHover;

            btnSelectAll.BackColor = BankTheme.CardBg;
            btnSelectAll.ForeColor = BankTheme.DarkInk;
            btnSelectAll.FlatAppearance.BorderColor = BankTheme.BorderPink;
            btnSelectAll.FlatAppearance.MouseOverBackColor = BankTheme.TileBg;

            btnUnselectAll.BackColor = BankTheme.CardBg;
            btnUnselectAll.ForeColor = BankTheme.MutedInk;
            btnUnselectAll.FlatAppearance.BorderColor = BankTheme.BorderPink;
            btnUnselectAll.FlatAppearance.MouseOverBackColor = BankTheme.TileBg;

            pnlTableCard.BackColor = BankTheme.CardBg;

            dgvHistory.BackgroundColor = BankTheme.CardBg;
            dgvHistory.GridColor = Color.FromArgb(252, 231, 243);
            dgvHistory.EnableHeadersVisualStyles = false;
            dgvHistory.ColumnHeadersDefaultCellStyle.BackColor = BankTheme.TileBg;
            dgvHistory.ColumnHeadersDefaultCellStyle.ForeColor = BankTheme.TitleRose;
            dgvHistory.ColumnHeadersDefaultCellStyle.SelectionBackColor = BankTheme.TileBg;
            dgvHistory.ColumnHeadersDefaultCellStyle.Alignment = DataGridViewContentAlignment.MiddleCenter;

            dgvHistory.DefaultCellStyle.BackColor = BankTheme.CardBg;
            dgvHistory.DefaultCellStyle.ForeColor = BankTheme.DarkInk;
            dgvHistory.DefaultCellStyle.SelectionBackColor = BankTheme.TileBg;
            dgvHistory.DefaultCellStyle.SelectionForeColor = BankTheme.DarkInk;
            dgvHistory.AlternatingRowsDefaultCellStyle.BackColor = Color.FromArgb(255, 249, 252);
            dgvHistory.AlternatingRowsDefaultCellStyle.SelectionBackColor = BankTheme.TileBg;
            dgvHistory.AlternatingRowsDefaultCellStyle.SelectionForeColor = BankTheme.DarkInk;

            colMaGD.DefaultCellStyle.Alignment = DataGridViewContentAlignment.MiddleCenter;
            colTime.DefaultCellStyle.Alignment = DataGridViewContentAlignment.MiddleCenter;
            colAmount.DefaultCellStyle.Alignment = DataGridViewContentAlignment.MiddleRight;
            colAmount.DefaultCellStyle.Font = new Font("Consolas", 10F, FontStyle.Bold);
            colBalanceAfter.DefaultCellStyle.Alignment = DataGridViewContentAlignment.MiddleRight;
            colBalanceAfter.DefaultCellStyle.Font = new Font("Consolas", 9.5F);
            colStatus.DefaultCellStyle.Alignment = DataGridViewContentAlignment.MiddleCenter;

            btnHistoryBack.Text = "QUAY LẠI MENU";
            BankTheme.StyleSecondaryButton(btnHistoryBack);
            btnPrintReceipt.Text = "IN BIÊN LAI / SAO KÊ";
            BankTheme.StylePrimaryButton(btnPrintReceipt);
        }

        private void InitializeEvents()
        {
            btnHistoryBack.Click += (s, e) => Form1.Instance.ShowScreen(new UcScreenMenu());
            btnPrintReceipt.Click += btnPrintReceipt_Click;

            cboFilterType.SelectedIndexChanged += (s, e) => RenderFilteredRows();
            btnSelectAll.Click += (s, e) => SetAllChecked(true);
            btnUnselectAll.Click += (s, e) => SetAllChecked(false);

            // Giữ khung bảng lịch sử cân đối khi phóng to / thu nhỏ
            this.Resize += (s, e) => CenterHistoryLayout();
            this.Load += (s, e) => CenterHistoryLayout();

            // Commit checkbox ngay khi người dùng click để cập nhật bộ đếm tức thì
            dgvHistory.CurrentCellDirtyStateChanged += (s, e) =>
            {
                if (dgvHistory.IsCurrentCellDirty && dgvHistory.CurrentCell is DataGridViewCheckBoxCell)
                {
                    dgvHistory.CommitEdit(DataGridViewDataErrorContexts.Commit);
                }
            };
            dgvHistory.CellValueChanged += (s, e) =>
            {
                if (e.ColumnIndex == 0 && e.RowIndex >= 0)
                {
                    UpdateSelectionCount();
                }
            };
        }

        private void CenterHistoryLayout()
        {
            int padX = Math.Max(16, (this.ClientSize.Width - 1040) / 2);
            int padY = Math.Max(12, (this.ClientSize.Height - 680) / 2);
            this.Padding = new Padding(padX, padY, padX, padY);
        }

        public void LoadHistoryData()
        {
            lblHistoryAcc.Text = $"Chủ tài khoản: {AtmSession.CurrentName.ToUpper()} (STK: {AtmSession.CurrentAccount})";
            AtmSession.RecentTransactions.Clear();

            try
            {
                string response = AtmClientSocket.SendCommand($"HISTORY|{AtmSession.CurrentAccount}");

                if (response.StartsWith("HISTORY_SUCCESS|"))
                {
                    string data = response.Substring("HISTORY_SUCCESS|".Length);
                    string[] rows = data.Split(';');

                    foreach (var row in rows)
                    {
                        if (string.IsNullOrWhiteSpace(row)) continue;
                        string[] cols = row.Split('#');
                        if (cols.Length >= 4)
                        {
                            string thoiGian = cols[0];
                            string loaiGD = cols[1];
                            decimal soTien = decimal.TryParse(cols[2], out decimal val) ? val : 0;
                            string trangThai = cols[3];
                            string maGD = cols.Length >= 5 ? cols[4] : "";
                            decimal? soDuSau = cols.Length >= 6 && decimal.TryParse(cols[5], out decimal balVal) ? balVal : null;

                            AtmSession.RecentTransactions.Add(new TransactionItem
                            {
                                MaGD = maGD,
                                ThoiGian = thoiGian,
                                LoaiGiaoDich = loaiGD,
                                SoTien = soTien,
                                SoDuSauGD = soDuSau,
                                TrangThai = trangThai
                            });
                        }
                    }
                }
            }
            catch
            {
                // Bỏ qua lỗi mạng, sẽ hiển thị trạng thái rỗng bên dưới
            }

            RenderFilteredRows();
        }

        private void RenderFilteredRows()
        {
            dgvHistory.Rows.Clear();
            _displayedTransactions.Clear();

            string filter = cboFilterType.SelectedItem?.ToString() ?? "Tất cả giao dịch";

            foreach (var tx in AtmSession.RecentTransactions)
            {
                if (!MatchesFilter(tx, filter)) continue;

                _displayedTransactions.Add(tx);
                string maGD = string.IsNullOrWhiteSpace(tx.MaGD) ? "—" : tx.MaGD;
                string strTien = tx.SoTien > 0 ? $"+{tx.SoTien:N0} VNĐ" : (tx.SoTien < 0 ? $"-{Math.Abs(tx.SoTien):N0} VNĐ" : "+0 VNĐ");
                string strBal = tx.SoDuSauGD.HasValue ? $"{tx.SoDuSauGD.Value:N0} VNĐ" : "—";

                int rowIndex = dgvHistory.Rows.Add(true, maGD, tx.ThoiGian, tx.LoaiGiaoDich, strTien, strBal, tx.TrangThai);

                if (tx.SoTien >= 0)
                {
                    dgvHistory.Rows[rowIndex].Cells[4].Style.ForeColor = BankTheme.SuccessGreen;
                }
                else
                {
                    dgvHistory.Rows[rowIndex].Cells[4].Style.ForeColor = BankTheme.DangerRose;
                }
            }

            if (_displayedTransactions.Count == 0)
            {
                string emptyMsg = AtmSession.RecentTransactions.Count == 0
                    ? "Chưa có giao dịch phát sinh"
                    : "Không có giao dịch khớp bộ lọc";
                int idx = dgvHistory.Rows.Add(false, "—", DateTime.Now.ToString("dd/MM/yyyy HH:mm"), emptyMsg, "0 VNĐ", "—", "—");
                dgvHistory.Rows[idx].Cells[0].ReadOnly = true;
            }

            UpdateSelectionCount();
        }

        private static bool MatchesFilter(TransactionItem tx, string filter)
        {
            if (filter == "Tất cả giao dịch") return true;
            string loai = tx.LoaiGiaoDich.ToLowerInvariant();
            return filter switch
            {
                "Rút tiền" => loai.Contains("rút"),
                "Chuyển khoản" => loai.Contains("chuyển") && !loai.Contains("nhận"),
                "Nhận chuyển khoản" => loai.Contains("nhận"),
                _ => true
            };
        }

        private void SetAllChecked(bool isChecked)
        {
            if (_displayedTransactions.Count == 0) return;

            for (int i = 0; i < _displayedTransactions.Count && i < dgvHistory.Rows.Count; i++)
            {
                dgvHistory.Rows[i].Cells[0].Value = isChecked;
            }
            UpdateSelectionCount();
        }

        private void UpdateSelectionCount()
        {
            int total = _displayedTransactions.Count;
            int selected = 0;
            for (int i = 0; i < total && i < dgvHistory.Rows.Count; i++)
            {
                if (Convert.ToBoolean(dgvHistory.Rows[i].Cells[0].Value))
                {
                    selected++;
                }
            }
            lblSelectCount.Text = $"Đã chọn {selected} / {total} để in";
        }

        private List<TransactionItem> GetSelectedTransactions()
        {
            var result = new List<TransactionItem>();
            for (int i = 0; i < _displayedTransactions.Count && i < dgvHistory.Rows.Count; i++)
            {
                if (Convert.ToBoolean(dgvHistory.Rows[i].Cells[0].Value))
                {
                    result.Add(_displayedTransactions[i]);
                }
            }
            return result;
        }

        private void btnPrintReceipt_Click(object? sender, EventArgs e)
        {
            var selectedList = GetSelectedTransactions();
            if (_displayedTransactions.Count > 0 && selectedList.Count == 0)
            {
                MessageBox.Show(
                    "Vui lòng tích chọn ít nhất 1 giao dịch muốn in ở cột [In]!",
                    "Chưa chọn giao dịch",
                    MessageBoxButtons.OK,
                    MessageBoxIcon.Warning);
                return;
            }

            using (var receiptForm = new FormReceipt(selectedList))
            {
                receiptForm.ShowDialog(this);
            }
        }
    }
}
