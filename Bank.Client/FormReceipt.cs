using System;
using System.Collections.Generic;
using System.Diagnostics;
using System.Drawing;
using System.Globalization;
using System.IO;
using System.Linq;
using System.Text;
using System.Windows.Forms;
using Bank.Client.Screens;

namespace Bank.Client
{
    public class FormReceipt : Form
    {
        private readonly List<TransactionItem> _transactions;
        private List<TransactionItem> _filteredTransactions = new();
        private readonly string _receiptCode;
        private bool _suppressItemCheck;

        // Left options controls
        private CheckBox chkMeta = null!;
        private CheckBox chkAccount = null!;
        private CheckBox chkBalance = null!;

        private CheckBox chkColMaGD = null!;
        private CheckBox chkColTime = null!;
        private CheckBox chkColType = null!;
        private CheckBox chkColAmount = null!;
        private CheckBox chkColBalanceAfter = null!;
        private CheckBox chkColStatus = null!;

        private ComboBox cboTimeFilter = null!;
        private Panel pnlCustomDate = null!;
        private DateTimePicker dtpFrom = null!;
        private DateTimePicker dtpTo = null!;
        private Panel pnlTopOpts = null!;
        private Label lblSec3Header = null!;
        private Button btnSelectAll = null!;
        private Button btnUnselectAll = null!;
        private CheckedListBox clbTransactions = null!;
        private Label lblSelectionSummary = null!;

        // Right preview controls
        private Panel pnlPaperScroll = null!;
        private Panel pnlPaperContent = null!;

        private Button btnClose = null!;
        private Button btnExportFile = null!;

        public FormReceipt(List<TransactionItem>? selectedTransactions = null)
        {
            _transactions = selectedTransactions ?? AtmSession.RecentTransactions ?? new List<TransactionItem>();
            _receiptCode = $"TXN-{DateTime.Now:yyyyMMdd}-{DateTime.Now.Millisecond:D4}";
            InitializeComponent();
            PopulateTransactionChecklist();
            RefreshPreview();
        }

        private void InitializeComponent()
        {
            this.AutoScaleDimensions = new SizeF(7F, 15F);
            this.AutoScaleMode = AutoScaleMode.Font;
            this.ClientSize = new Size(1020, 680);
            this.MinimumSize = new Size(900, 600);
            this.StartPosition = FormStartPosition.CenterParent;
            this.BackColor = BankTheme.ScreenBg;
            this.Text = "TÙY CHỌN & IN BIÊN LAI SAO KÊ ATM - EPU BANK";

            // Main container with padding
            var pnlRoot = new Panel
            {
                Dock = DockStyle.Fill,
                Padding = new Padding(16, 14, 16, 12),
                BackColor = BankTheme.ScreenBg
            };

            // Bottom action bar
            var pnlBottom = new Panel
            {
                Dock = DockStyle.Bottom,
                Height = 54,
                BackColor = BankTheme.ScreenBg
            };

            btnExportFile = new Button
            {
                Text = "In biên lai / Xuất Notepad (.txt)",
                Font = new Font("Segoe UI", 10F, FontStyle.Bold),
                Size = new Size(255, 40),
                Anchor = AnchorStyles.Top | AnchorStyles.Right,
                Location = new Point(pnlRoot.Width - 271, 8)
            };
            BankTheme.StylePrimaryButton(btnExportFile);
            btnExportFile.Click += BtnExportFile_Click;

            btnClose = new Button
            {
                Text = "Đóng",
                Font = new Font("Segoe UI", 10F, FontStyle.Bold),
                Size = new Size(105, 40),
                Anchor = AnchorStyles.Top | AnchorStyles.Right,
                Location = new Point(pnlRoot.Width - 386, 8)
            };
            BankTheme.StyleSecondaryButton(btnClose);
            btnClose.Click += (s, e) => this.Close();

            pnlBottom.Controls.Add(btnClose);
            pnlBottom.Controls.Add(btnExportFile);

            // Two-column split layout
            var tblMain = new TableLayoutPanel
            {
                Dock = DockStyle.Fill,
                ColumnCount = 2,
                RowCount = 1,
                BackColor = Color.Transparent
            };
            tblMain.ColumnStyles.Add(new ColumnStyle(SizeType.Absolute, 325F));
            tblMain.ColumnStyles.Add(new ColumnStyle(SizeType.Percent, 100F));
            tblMain.RowStyles.Add(new RowStyle(SizeType.Percent, 100F));

            // LEFT CARD: Options
            var pnlLeftCard = BuildOptionsCard();
            // RIGHT CARD: Live Preview
            var pnlRightCard = BuildPreviewCard();

            tblMain.Controls.Add(pnlLeftCard, 0, 0);
            tblMain.Controls.Add(pnlRightCard, 1, 0);

            pnlRoot.Controls.Add(tblMain);
            pnlRoot.Controls.Add(pnlBottom);
            this.Controls.Add(pnlRoot);

            // Adjust bottom buttons alignment cleanly on resize
            pnlBottom.Resize += (s, e) =>
            {
                btnExportFile.Location = new Point(pnlBottom.Width - btnExportFile.Width, 10);
                btnClose.Location = new Point(btnExportFile.Left - btnClose.Width - 10, 10);
            };
        }

        private Panel BuildOptionsCard()
        {
            var card = new Panel
            {
                Dock = DockStyle.Fill,
                BackColor = Color.White,
                BorderStyle = BorderStyle.FixedSingle,
                Margin = new Padding(0, 0, 12, 0),
                Padding = new Padding(14, 12, 14, 10)
            };

            var lblTitle = new Label
            {
                Text = "Tùy chọn nội dung in biên lai",
                Font = new Font("Segoe UI", 11.5F, FontStyle.Bold),
                ForeColor = BankTheme.TitleRose,
                Dock = DockStyle.Top,
                Height = 30
            };

            // Bottom summary
            lblSelectionSummary = new Label
            {
                Text = "Đang chọn 0 / 0 giao dịch • 5 cột",
                Font = new Font("Segoe UI", 9F, FontStyle.Bold),
                ForeColor = BankTheme.MutedInk,
                Dock = DockStyle.Bottom,
                Height = 24,
                TextAlign = ContentAlignment.MiddleLeft
            };

            // Top options container (Sections 1 & 2) - fixed height so it never collapses
            pnlTopOpts = new Panel
            {
                Dock = DockStyle.Top,
                Width = 295
            };

            int y = 2;
            pnlTopOpts.Controls.Add(CreateSectionHeader("1. Thông tin chung", ref y));
            chkMeta = CreateOptionCheck(pnlTopOpts, "Mã biên lai, thời gian & trạm ATM", true, ref y);
            chkAccount = CreateOptionCheck(pnlTopOpts, "Chủ tài khoản & số tài khoản", true, ref y);
            chkBalance = CreateOptionCheck(pnlTopOpts, "Số dư khả dụng & phí dịch vụ", true, ref y);

            y += 6;
            pnlTopOpts.Controls.Add(CreateSectionHeader("2. Trường chi tiết giao dịch", ref y));
            chkColMaGD = CreateOptionCheck(pnlTopOpts, "Mã giao dịch", true, ref y);
            chkColTime = CreateOptionCheck(pnlTopOpts, "Thời gian giao dịch", true, ref y);
            chkColType = CreateOptionCheck(pnlTopOpts, "Loại giao dịch", true, ref y);
            chkColAmount = CreateOptionCheck(pnlTopOpts, "Số tiền (+/-)", true, ref y);
            chkColBalanceAfter = CreateOptionCheck(pnlTopOpts, "Số dư sau giao dịch", true, ref y);
            chkColStatus = CreateOptionCheck(pnlTopOpts, "Trạng thái", false, ref y);

            y += 6;
            lblSec3Header = CreateSectionHeader($"3. Giao dịch được chọn in ({_transactions.Count})", ref y);
            pnlTopOpts.Controls.Add(lblSec3Header);

            // Bộ lọc thời gian
            cboTimeFilter = new ComboBox
            {
                DropDownStyle = ComboBoxStyle.DropDownList,
                FlatStyle = FlatStyle.Flat,
                Font = new Font("Segoe UI", 9F),
                Location = new Point(0, y),
                Size = new Size(292, 24),
                BackColor = Color.FromArgb(255, 250, 252),
                ForeColor = BankTheme.DarkInk
            };
            cboTimeFilter.Items.AddRange(new object[]
            {
                "Tất cả thời gian",
                "Hôm nay",
                "7 ngày gần nhất",
                "30 ngày gần nhất",
                "Tháng này",
                "Chọn khoảng ngày..."
            });
            cboTimeFilter.SelectedIndex = 0;
            cboTimeFilter.SelectedIndexChanged += (s, e) => OnTimeFilterChanged();
            pnlTopOpts.Controls.Add(cboTimeFilter);
            y += 28;

            // Khoảng ngày tùy chọn (ẩn mặc định, hiện khi chọn "Chọn khoảng ngày...")
            pnlCustomDate = new Panel
            {
                Location = new Point(0, y),
                Size = new Size(292, 28),
                Visible = false
            };
            var lblFrom = new Label { Text = "Từ:", Location = new Point(0, 5), Size = new Size(24, 18), Font = new Font("Segoe UI", 8.5F), ForeColor = BankTheme.MutedInk };
            dtpFrom = new DateTimePicker { Format = DateTimePickerFormat.Short, Location = new Point(24, 2), Size = new Size(116, 22), Font = new Font("Segoe UI", 8.5F), Value = DateTime.Today.AddDays(-30) };
            var lblTo = new Label { Text = "→", Location = new Point(143, 5), Size = new Size(18, 18), Font = new Font("Segoe UI", 8.5F), ForeColor = BankTheme.MutedInk, TextAlign = ContentAlignment.MiddleCenter };
            dtpTo = new DateTimePicker { Format = DateTimePickerFormat.Short, Location = new Point(163, 2), Size = new Size(128, 22), Font = new Font("Segoe UI", 8.5F), Value = DateTime.Today };
            dtpFrom.ValueChanged += (s, e) => { PopulateTransactionChecklist(); RefreshPreview(); };
            dtpTo.ValueChanged += (s, e) => { PopulateTransactionChecklist(); RefreshPreview(); };
            pnlCustomDate.Controls.Add(lblFrom);
            pnlCustomDate.Controls.Add(dtpFrom);
            pnlCustomDate.Controls.Add(lblTo);
            pnlCustomDate.Controls.Add(dtpTo);
            pnlTopOpts.Controls.Add(pnlCustomDate);

            // Select All / Unselect All buttons row
            var pnlBtns = new Panel
            {
                Location = new Point(0, y),
                Size = new Size(292, 34)
            };
            pnlBtns.Tag = y; // lưu vị trí gốc để dịch xuống khi hiện pnlCustomDate

            btnSelectAll = new Button
            {
                Text = "Chọn hết",
                Font = new Font("Segoe UI", 9F, FontStyle.Bold),
                Location = new Point(0, 2),
                Size = new Size(141, 28),
                FlatStyle = FlatStyle.Flat,
                BackColor = BankTheme.CardBg,
                ForeColor = BankTheme.DarkInk,
                Cursor = Cursors.Hand
            };
            btnSelectAll.FlatAppearance.BorderColor = BankTheme.BorderPink;
            btnSelectAll.Click += (s, e) => SetAllTransactionsChecked(true);

            btnUnselectAll = new Button
            {
                Text = "Bỏ hết",
                Font = new Font("Segoe UI", 9F, FontStyle.Bold),
                Location = new Point(150, 2),
                Size = new Size(141, 28),
                FlatStyle = FlatStyle.Flat,
                BackColor = BankTheme.CardBg,
                ForeColor = BankTheme.MutedInk,
                Cursor = Cursors.Hand
            };
            btnUnselectAll.FlatAppearance.BorderColor = BankTheme.BorderPink;
            btnUnselectAll.Click += (s, e) => SetAllTransactionsChecked(false);

            pnlBtns.Controls.Add(btnSelectAll);
            pnlBtns.Controls.Add(btnUnselectAll);
            pnlTopOpts.Controls.Add(pnlBtns);
            pnlTopOpts.Height = y + 36;

            // Checklist for transactions
            clbTransactions = new CheckedListBox
            {
                Dock = DockStyle.Fill,
                CheckOnClick = true,
                BorderStyle = BorderStyle.FixedSingle,
                Font = new Font("Segoe UI", 9F),
                ForeColor = BankTheme.DarkInk,
                BackColor = Color.FromArgb(255, 250, 252),
                IntegralHeight = false
            };
            clbTransactions.ItemCheck += (s, e) =>
            {
                if (_suppressItemCheck || !this.IsHandleCreated || this.IsDisposed) return;
                // ItemCheck fires before state updates, so defer refresh
                this.BeginInvoke(new Action(RefreshPreview));
            };

            card.Controls.Add(clbTransactions);
            card.Controls.Add(pnlTopOpts);
            card.Controls.Add(lblTitle);
            card.Controls.Add(lblSelectionSummary);

            return card;
        }

        private Panel BuildPreviewCard()
        {
            var card = new Panel
            {
                Dock = DockStyle.Fill,
                BackColor = Color.White,
                BorderStyle = BorderStyle.FixedSingle,
                Padding = new Padding(16, 12, 16, 12)
            };

            var lblTitle = new Label
            {
                Text = "Xem trước nội dung biên lai sẽ in",
                Font = new Font("Segoe UI", 11.5F, FontStyle.Bold),
                ForeColor = BankTheme.TitleRose,
                Dock = DockStyle.Top,
                Height = 30
            };

            pnlPaperScroll = new Panel
            {
                Dock = DockStyle.Fill,
                AutoScroll = true,
                BackColor = Color.FromArgb(252, 252, 253),
                BorderStyle = BorderStyle.FixedSingle,
                Padding = new Padding(20, 14, 20, 14)
            };

            pnlPaperContent = new Panel
            {
                Dock = DockStyle.Top,
                AutoSize = true,
                AutoSizeMode = AutoSizeMode.GrowAndShrink,
                BackColor = Color.White,
                Padding = new Padding(18, 16, 18, 16)
            };

            pnlPaperScroll.Controls.Add(pnlPaperContent);
            card.Controls.Add(pnlPaperScroll);
            card.Controls.Add(lblTitle);

            return card;
        }

        private Label CreateSectionHeader(string text, ref int y)
        {
            var lbl = new Label
            {
                Text = text,
                Font = new Font("Segoe UI", 9.5F, FontStyle.Bold),
                ForeColor = BankTheme.DarkInk,
                Location = new Point(0, y),
                Size = new Size(292, 22)
            };
            y += 23;
            return lbl;
        }

        private CheckBox CreateOptionCheck(Panel parent, string text, bool isChecked, ref int y)
        {
            var chk = new CheckBox
            {
                Text = text,
                Checked = isChecked,
                Font = new Font("Segoe UI", 9.2F),
                ForeColor = BankTheme.DarkInk,
                Location = new Point(6, y),
                Size = new Size(286, 22),
                Cursor = Cursors.Hand
            };
            chk.CheckedChanged += (s, e) => RefreshPreview();
            parent.Controls.Add(chk);
            y += 22;
            return chk;
        }

        private void OnTimeFilterChanged()
        {
            bool custom = (cboTimeFilter.SelectedItem?.ToString() == "Chọn khoảng ngày...");
            pnlCustomDate.Visible = custom;

            var pnlBtns = pnlTopOpts.Controls.OfType<Panel>().FirstOrDefault(p => p.Tag is int);
            if (pnlBtns != null && pnlBtns.Tag is int baseY)
            {
                int newBtnY = custom ? baseY + 30 : baseY;
                pnlBtns.Location = new Point(0, newBtnY);
                pnlTopOpts.Height = newBtnY + 36;
            }

            PopulateTransactionChecklist();
            RefreshPreview();
        }

        private static bool TryParseTxDate(string thoiGian, out DateTime dt)
        {
            string[] formats = { "dd/MM/yyyy HH:mm:ss", "dd/MM/yyyy HH:mm", "dd/MM/yyyy" };
            return DateTime.TryParseExact(thoiGian.Trim(), formats, CultureInfo.InvariantCulture, DateTimeStyles.None, out dt);
        }

        private bool MatchesTimeFilter(TransactionItem tx)
        {
            string mode = cboTimeFilter?.SelectedItem?.ToString() ?? "Tất cả thời gian";
            if (mode == "Tất cả thời gian") return true;
            if (!TryParseTxDate(tx.ThoiGian, out DateTime txDate)) return true;

            DateTime today = DateTime.Today;
            return mode switch
            {
                "Hôm nay" => txDate.Date == today,
                "7 ngày gần nhất" => txDate.Date >= today.AddDays(-6) && txDate.Date <= today,
                "30 ngày gần nhất" => txDate.Date >= today.AddDays(-29) && txDate.Date <= today,
                "Tháng này" => txDate.Year == today.Year && txDate.Month == today.Month,
                "Chọn khoảng ngày..." => txDate.Date >= dtpFrom.Value.Date && txDate.Date <= dtpTo.Value.Date,
                _ => true
            };
        }

        private void PopulateTransactionChecklist()
        {
            _suppressItemCheck = true;
            try
            {
                _filteredTransactions = _transactions.Where(MatchesTimeFilter).ToList();
                if (lblSec3Header != null)
                {
                    lblSec3Header.Text = $"3. Giao dịch được chọn in ({_filteredTransactions.Count})";
                }

                clbTransactions.Items.Clear();
                foreach (var tx in _filteredTransactions)
                {
                    string signAmt = tx.SoTien > 0 ? $"+{tx.SoTien:N0} VNĐ" : (tx.SoTien < 0 ? $"-{Math.Abs(tx.SoTien):N0} VNĐ" : "0 VNĐ");
                    clbTransactions.Items.Add($"{tx.ThoiGian} | {signAmt}", true);
                }
            }
            finally
            {
                _suppressItemCheck = false;
            }
        }

        private void SetAllTransactionsChecked(bool isChecked)
        {
            _suppressItemCheck = true;
            try
            {
                for (int i = 0; i < clbTransactions.Items.Count; i++)
                {
                    clbTransactions.SetItemChecked(i, isChecked);
                }
            }
            finally
            {
                _suppressItemCheck = false;
            }
            RefreshPreview();
        }

        private List<TransactionItem> GetCheckedTransactions()
        {
            var list = new List<TransactionItem>();
            for (int i = 0; i < clbTransactions.Items.Count && i < _filteredTransactions.Count; i++)
            {
                if (clbTransactions.GetItemChecked(i))
                {
                    list.Add(_filteredTransactions[i]);
                }
            }
            return list;
        }

        private int CountSelectedColumns()
        {
            int count = 0;
            if (chkColMaGD.Checked) count++;
            if (chkColTime.Checked) count++;
            if (chkColType.Checked) count++;
            if (chkColAmount.Checked) count++;
            if (chkColBalanceAfter.Checked) count++;
            if (chkColStatus.Checked) count++;
            return count;
        }

        private void RefreshPreview()
        {
            var selectedTxs = GetCheckedTransactions();
            int colCount = CountSelectedColumns();
            lblSelectionSummary.Text = $"Đang chọn {selectedTxs.Count} / {_filteredTransactions.Count} giao dịch • {colCount} cột";

            pnlPaperContent.SuspendLayout();
            pnlPaperContent.Controls.Clear();

            int paperWidth = Math.Max(560, pnlPaperScroll.ClientSize.Width - 60);
            int y = 10;

            // Header
            AddCenteredLabel("NGÂN HÀNG ĐIỆN LỰC — EPU BANK", new Font("Segoe UI", 13.5F, FontStyle.Bold), BankTheme.TitleRose, paperWidth, ref y, 28);
            AddCenteredLabel("BIÊN LAI SAO KÊ GIAO DỊCH ATM", new Font("Segoe UI", 9.5F, FontStyle.Bold), BankTheme.MutedInk, paperWidth, ref y, 22);
            AddDivider(paperWidth, ref y);

            // Metadata
            bool hasAnyMeta = chkMeta.Checked || chkAccount.Checked;
            if (chkMeta.Checked)
            {
                AddMetaLine("Mã biên lai:", _receiptCode, paperWidth, ref y);
                AddMetaLine("Thời gian in:", DateTime.Now.ToString("dd/MM/yyyy HH:mm:ss"), paperWidth, ref y);
                AddMetaLine("Trạm ATM:", $"{AtmSession.CurrentAtmId} - {AtmSession.CurrentAtmName}", paperWidth, ref y);
            }
            if (chkAccount.Checked)
            {
                string maskedCard = AtmSession.CurrentCard.Length >= 8
                    ? AtmSession.CurrentCard.Substring(0, 4) + " **** **** " + AtmSession.CurrentCard.Substring(AtmSession.CurrentCard.Length - 4)
                    : AtmSession.CurrentCard;
                AddMetaLine("Chủ tài khoản:", AtmSession.CurrentName.ToUpper(), paperWidth, ref y);
                AddMetaLine("Số tài khoản:", $"{AtmSession.CurrentAccount} ({maskedCard})", paperWidth, ref y);
            }
            if (hasAnyMeta)
            {
                AddDivider(paperWidth, ref y);
            }

            // Transaction Table
            if (colCount > 0)
            {
                y = BuildPreviewTransactionTable(selectedTxs, paperWidth, y);
                AddDivider(paperWidth, ref y);
            }

            // Balance & Fee
            if (chkBalance.Checked)
            {
                AddCenteredLabel($"SỐ DƯ KHẢ DỤNG: {AtmSession.CurrentBalance:N0} VNĐ", new Font("Segoe UI", 11F, FontStyle.Bold), Color.FromArgb(5, 150, 105), paperWidth, ref y, 24);
                AddCenteredLabel("PHÍ DỊCH VỤ: 0 VNĐ (MIỄN PHÍ)", new Font("Segoe UI", 8.5F, FontStyle.Bold), BankTheme.MutedInk, paperWidth, ref y, 20);
            }

            // Barcode & Footer
            AddCenteredLabel("||| | ||||| || |||| ||| ||||| || ||| ||||| |||| ||", new Font("Consolas", 13F, FontStyle.Bold), Color.FromArgb(51, 65, 85), paperWidth, ref y, 26);
            AddCenteredLabel("CẢM ƠN QUÝ KHÁCH ĐÃ SỬ DỤNG DỊCH VỤ EPU BANK!", new Font("Segoe UI", 8.5F, FontStyle.Italic), BankTheme.MutedInk, paperWidth, ref y, 18);
            AddCenteredLabel("Tổng đài hỗ trợ 24/7: 1900 123 456", new Font("Segoe UI", 8.5F, FontStyle.Italic), BankTheme.MutedInk, paperWidth, ref y, 18);

            pnlPaperContent.Size = new Size(paperWidth + 36, y + 14);
            pnlPaperContent.ResumeLayout();
        }

        private int BuildPreviewTransactionTable(List<TransactionItem> txs, int width, int startY)
        {
            var cols = new List<(string Header, float Weight, ContentAlignment Align)>();
            if (chkColMaGD.Checked) cols.Add(("Mã GD", 17F, ContentAlignment.MiddleLeft));
            if (chkColTime.Checked) cols.Add(("Thời gian", 20F, ContentAlignment.MiddleLeft));
            if (chkColType.Checked) cols.Add(("Loại giao dịch", 24F, ContentAlignment.MiddleLeft));
            if (chkColAmount.Checked) cols.Add(("Số tiền", 19F, ContentAlignment.MiddleRight));
            if (chkColBalanceAfter.Checked) cols.Add(("Số dư sau GD", 19F, ContentAlignment.MiddleRight));
            if (chkColStatus.Checked) cols.Add(("Trạng thái", 13F, ContentAlignment.MiddleCenter));

            int rowCount = Math.Max(2, txs.Count + 1);
            var tbl = new TableLayoutPanel
            {
                Location = new Point(18, startY),
                Width = width,
                Height = rowCount * 24 + 4,
                ColumnCount = cols.Count,
                RowCount = rowCount,
                BackColor = Color.White
            };

            foreach (var c in cols)
            {
                tbl.ColumnStyles.Add(new ColumnStyle(SizeType.Percent, c.Weight));
            }
            for (int r = 0; r < rowCount; r++)
            {
                tbl.RowStyles.Add(new RowStyle(SizeType.Absolute, 24F));
            }

            // Header row
            for (int c = 0; c < cols.Count; c++)
            {
                tbl.Controls.Add(new Label
                {
                    Text = cols[c].Header,
                    Font = new Font("Segoe UI", 8.5F, FontStyle.Bold),
                    ForeColor = Color.FromArgb(15, 23, 42),
                    Dock = DockStyle.Fill,
                    TextAlign = cols[c].Align
                }, c, 0);
            }

            if (txs.Count == 0)
            {
                tbl.Controls.Add(new Label
                {
                    Text = "(Chưa chọn giao dịch nào)",
                    Font = new Font("Segoe UI", 8.5F, FontStyle.Italic),
                    ForeColor = BankTheme.MutedInk,
                    Dock = DockStyle.Fill,
                    TextAlign = ContentAlignment.MiddleLeft
                }, 0, 1);
            }
            else
            {
                for (int r = 0; r < txs.Count; r++)
                {
                    var tx = txs[r];
                    int colIdx = 0;

                    if (chkColMaGD.Checked)
                    {
                        tbl.Controls.Add(CreateCell(string.IsNullOrWhiteSpace(tx.MaGD) ? "—" : tx.MaGD, new Font("Consolas", 8F), Color.FromArgb(51, 65, 85), ContentAlignment.MiddleLeft), colIdx++, r + 1);
                    }
                    if (chkColTime.Checked)
                    {
                        tbl.Controls.Add(CreateCell(tx.ThoiGian, new Font("Consolas", 8F), Color.FromArgb(51, 65, 85), ContentAlignment.MiddleLeft), colIdx++, r + 1);
                    }
                    if (chkColType.Checked)
                    {
                        tbl.Controls.Add(CreateCell(tx.LoaiGiaoDich, new Font("Segoe UI", 8.3F), Color.FromArgb(15, 23, 42), ContentAlignment.MiddleLeft), colIdx++, r + 1);
                    }
                    if (chkColAmount.Checked)
                    {
                        string strTien = tx.SoTien > 0 ? $"+{tx.SoTien:N0} VNĐ" : (tx.SoTien < 0 ? $"-{Math.Abs(tx.SoTien):N0} VNĐ" : "+0 VNĐ");
                        Color colorTien = tx.SoTien > 0 ? Color.FromArgb(5, 150, 105) : (tx.SoTien < 0 ? Color.FromArgb(220, 38, 38) : Color.FromArgb(71, 85, 105));
                        tbl.Controls.Add(CreateCell(strTien, new Font("Consolas", 8.3F, FontStyle.Bold), colorTien, ContentAlignment.MiddleRight), colIdx++, r + 1);
                    }
                    if (chkColBalanceAfter.Checked)
                    {
                        string strBal = tx.SoDuSauGD.HasValue ? $"{tx.SoDuSauGD.Value:N0} VNĐ" : "—";
                        tbl.Controls.Add(CreateCell(strBal, new Font("Consolas", 8F), Color.FromArgb(51, 65, 85), ContentAlignment.MiddleRight), colIdx++, r + 1);
                    }
                    if (chkColStatus.Checked)
                    {
                        tbl.Controls.Add(CreateCell(tx.TrangThai, new Font("Segoe UI", 8F), Color.FromArgb(5, 150, 105), ContentAlignment.MiddleCenter), colIdx++, r + 1);
                    }
                }
            }

            pnlPaperContent.Controls.Add(tbl);
            return startY + tbl.Height + 6;
        }

        private static Label CreateCell(string text, Font font, Color color, ContentAlignment align)
        {
            return new Label
            {
                Text = text,
                Font = font,
                ForeColor = color,
                Dock = DockStyle.Fill,
                TextAlign = align,
                AutoEllipsis = true
            };
        }

        private void AddCenteredLabel(string text, Font font, Color color, int width, ref int y, int height)
        {
            pnlPaperContent.Controls.Add(new Label
            {
                Text = text,
                Font = font,
                ForeColor = color,
                Location = new Point(18, y),
                Size = new Size(width, height),
                TextAlign = ContentAlignment.MiddleCenter
            });
            y += height;
        }

        private void AddMetaLine(string label, string value, int width, ref int y)
        {
            int leftW = (int)(width * 0.38);
            pnlPaperContent.Controls.Add(new Label
            {
                Text = label,
                Font = new Font("Segoe UI", 9F),
                ForeColor = BankTheme.MutedInk,
                Location = new Point(18, y),
                Size = new Size(leftW, 22),
                TextAlign = ContentAlignment.MiddleLeft
            });
            pnlPaperContent.Controls.Add(new Label
            {
                Text = value,
                Font = new Font("Segoe UI", 9F, FontStyle.Bold),
                ForeColor = Color.FromArgb(15, 23, 42),
                Location = new Point(18 + leftW, y),
                Size = new Size(width - leftW, 22),
                TextAlign = ContentAlignment.MiddleLeft
            });
            y += 22;
        }

        private void AddDivider(int width, ref int y)
        {
            pnlPaperContent.Controls.Add(new Label
            {
                Text = new string('-', 95),
                Font = new Font("Consolas", 8F),
                ForeColor = Color.FromArgb(203, 213, 225),
                Location = new Point(18, y),
                Size = new Size(width, 14),
                TextAlign = ContentAlignment.MiddleCenter
            });
            y += 16;
        }

        private void BtnExportFile_Click(object? sender, EventArgs e)
        {
            var selectedTxs = GetCheckedTransactions();
            if (_transactions.Count > 0 && selectedTxs.Count == 0)
            {
                MessageBox.Show("Vui lòng chọn ít nhất 1 giao dịch để in!", "Chưa chọn giao dịch", MessageBoxButtons.OK, MessageBoxIcon.Warning);
                return;
            }

            try
            {
                string filePath = Path.Combine(AppDomain.CurrentDomain.BaseDirectory, $"BienLai_ATM_{AtmSession.CurrentAccount}.txt");
                var sb = new StringBuilder();
                sb.AppendLine("==========================================================================");
                sb.AppendLine("                      NGÂN HÀNG ĐIỆN LỰC - EPU BANK                       ");
                sb.AppendLine("                      BIÊN LAI SAO KÊ GIAO DỊCH ATM                       ");
                sb.AppendLine("==========================================================================");

                if (chkMeta.Checked)
                {
                    sb.AppendLine($"MÃ BIÊN LAI  : {_receiptCode}");
                    sb.AppendLine($"THỜI GIAN IN : {DateTime.Now:dd/MM/yyyy HH:mm:ss}");
                    sb.AppendLine($"TRẠM ATM     : {AtmSession.CurrentAtmId} - {AtmSession.CurrentAtmName}");
                }
                if (chkAccount.Checked)
                {
                    sb.AppendLine($"CHỦ TÀI KHOẢN: {AtmSession.CurrentName.ToUpper()}");
                    sb.AppendLine($"SỐ TÀI KHOẢN : {AtmSession.CurrentAccount}");
                }

                if (CountSelectedColumns() > 0)
                {
                    sb.AppendLine("--------------------------------------------------------------------------");
                    sb.AppendLine($"DANH SÁCH GIAO DỊCH ĐÃ CHỌN ({selectedTxs.Count} GIAO DỊCH):");

                    if (selectedTxs.Count == 0)
                    {
                        sb.AppendLine("  (Chưa có giao dịch phát sinh)");
                    }
                    else
                    {
                        for (int i = 0; i < selectedTxs.Count; i++)
                        {
                            var tx = selectedTxs[i];
                            var parts = new List<string>();
                            if (chkColMaGD.Checked) parts.Add(string.IsNullOrWhiteSpace(tx.MaGD) ? "—" : tx.MaGD);
                            if (chkColTime.Checked) parts.Add(tx.ThoiGian);
                            if (chkColType.Checked) parts.Add(tx.LoaiGiaoDich);
                            if (chkColAmount.Checked)
                            {
                                string strTien = tx.SoTien > 0 ? $"+{tx.SoTien:N0} VNĐ" : (tx.SoTien < 0 ? $"-{Math.Abs(tx.SoTien):N0} VNĐ" : "0 VNĐ");
                                parts.Add(strTien);
                            }
                            if (chkColBalanceAfter.Checked)
                            {
                                parts.Add(tx.SoDuSauGD.HasValue ? $"SD sau: {tx.SoDuSauGD.Value:N0} VNĐ" : "SD sau: —");
                            }
                            if (chkColStatus.Checked) parts.Add(tx.TrangThai);

                            sb.AppendLine($" {i + 1,2}. {string.Join(" | ", parts)}");
                        }
                    }
                }

                if (chkBalance.Checked)
                {
                    sb.AppendLine("--------------------------------------------------------------------------");
                    sb.AppendLine($"SỐ DƯ KHẢ DỤNG : {AtmSession.CurrentBalance:N0} VNĐ");
                    sb.AppendLine("PHÍ DỊCH VỤ    : 0 VNĐ (MIỄN PHÍ)");
                }

                sb.AppendLine("==========================================================================");
                sb.AppendLine("                 CẢM ƠN QUÝ KHÁCH ĐÃ SỬ DỤNG DỊCH VỤ!                     ");
                sb.AppendLine("                     HOTLINE CSKH: 1900 123 456                           ");
                sb.AppendLine("==========================================================================");

                File.WriteAllText(filePath, sb.ToString(), Encoding.UTF8);

                Process.Start(new ProcessStartInfo
                {
                    FileName = "notepad.exe",
                    Arguments = $"\"{filePath}\"",
                    UseShellExecute = true
                });
            }
            catch (Exception ex)
            {
                MessageBox.Show("Lỗi khi xuất biên lai: " + ex.Message, "Lỗi", MessageBoxButtons.OK, MessageBoxIcon.Error);
            }
        }
    }
}
