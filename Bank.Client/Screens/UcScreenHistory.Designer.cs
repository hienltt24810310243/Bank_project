namespace Bank.Client.Screens
{
    partial class UcScreenHistory
    {
        private System.ComponentModel.IContainer components = null;

        protected override void Dispose(bool disposing)
        {
            if (disposing && (components != null))
            {
                components.Dispose();
            }
            base.Dispose(disposing);
        }

        #region Component Designer generated code

        private void InitializeComponent()
        {
            System.Windows.Forms.DataGridViewCellStyle headerStyle = new System.Windows.Forms.DataGridViewCellStyle();
            System.Windows.Forms.DataGridViewCellStyle cellStyle = new System.Windows.Forms.DataGridViewCellStyle();
            this.lblHistoryTitle = new System.Windows.Forms.Label();
            this.lblHistoryAcc = new System.Windows.Forms.Label();
            this.pnlFilterBar = new System.Windows.Forms.Panel();
            this.lblFilter = new System.Windows.Forms.Label();
            this.cboFilterType = new System.Windows.Forms.ComboBox();
            this.lblSelectCount = new System.Windows.Forms.Label();
            this.btnSelectAll = new System.Windows.Forms.Button();
            this.btnUnselectAll = new System.Windows.Forms.Button();
            this.pnlTableCard = new System.Windows.Forms.Panel();
            this.dgvHistory = new System.Windows.Forms.DataGridView();
            this.colSelect = new System.Windows.Forms.DataGridViewCheckBoxColumn();
            this.colMaGD = new System.Windows.Forms.DataGridViewTextBoxColumn();
            this.colTime = new System.Windows.Forms.DataGridViewTextBoxColumn();
            this.colType = new System.Windows.Forms.DataGridViewTextBoxColumn();
            this.colAmount = new System.Windows.Forms.DataGridViewTextBoxColumn();
            this.colBalanceAfter = new System.Windows.Forms.DataGridViewTextBoxColumn();
            this.colStatus = new System.Windows.Forms.DataGridViewTextBoxColumn();
            this.pnlBottomBar = new System.Windows.Forms.Panel();
            this.btnHistoryBack = new System.Windows.Forms.Button();
            this.btnPrintReceipt = new System.Windows.Forms.Button();
            this.pnlFilterBar.SuspendLayout();
            this.pnlTableCard.SuspendLayout();
            ((System.ComponentModel.ISupportInitialize)(this.dgvHistory)).BeginInit();
            this.pnlBottomBar.SuspendLayout();
            this.SuspendLayout();
            // 
            // lblHistoryTitle
            // 
            this.lblHistoryTitle.Dock = System.Windows.Forms.DockStyle.Top;
            this.lblHistoryTitle.Font = new System.Drawing.Font("Segoe UI", 16F, System.Drawing.FontStyle.Bold, System.Drawing.GraphicsUnit.Point);
            this.lblHistoryTitle.Location = new System.Drawing.Point(16, 12);
            this.lblHistoryTitle.Name = "lblHistoryTitle";
            this.lblHistoryTitle.Size = new System.Drawing.Size(590, 36);
            this.lblHistoryTitle.TabIndex = 0;
            this.lblHistoryTitle.Text = "TẤT CẢ LỊCH SỬ GIAO DỊCH";
            this.lblHistoryTitle.TextAlign = System.Drawing.ContentAlignment.MiddleCenter;
            // 
            // lblHistoryAcc
            // 
            this.lblHistoryAcc.Dock = System.Windows.Forms.DockStyle.Top;
            this.lblHistoryAcc.Font = new System.Drawing.Font("Segoe UI", 10.5F, System.Drawing.FontStyle.Regular, System.Drawing.GraphicsUnit.Point);
            this.lblHistoryAcc.Location = new System.Drawing.Point(16, 48);
            this.lblHistoryAcc.Name = "lblHistoryAcc";
            this.lblHistoryAcc.Size = new System.Drawing.Size(590, 26);
            this.lblHistoryAcc.TabIndex = 1;
            this.lblHistoryAcc.Text = "Chủ tài khoản: ...";
            this.lblHistoryAcc.TextAlign = System.Drawing.ContentAlignment.MiddleCenter;
            // 
            // pnlFilterBar
            // 
            this.pnlFilterBar.Controls.Add(this.btnUnselectAll);
            this.pnlFilterBar.Controls.Add(this.btnSelectAll);
            this.pnlFilterBar.Controls.Add(this.lblSelectCount);
            this.pnlFilterBar.Controls.Add(this.cboFilterType);
            this.pnlFilterBar.Controls.Add(this.lblFilter);
            this.pnlFilterBar.Dock = System.Windows.Forms.DockStyle.Top;
            this.pnlFilterBar.Location = new System.Drawing.Point(16, 74);
            this.pnlFilterBar.Name = "pnlFilterBar";
            this.pnlFilterBar.Padding = new System.Windows.Forms.Padding(0, 6, 0, 8);
            this.pnlFilterBar.Size = new System.Drawing.Size(590, 44);
            this.pnlFilterBar.TabIndex = 2;
            // 
            // lblFilter
            // 
            this.lblFilter.AutoSize = true;
            this.lblFilter.Font = new System.Drawing.Font("Segoe UI", 9.5F, System.Drawing.FontStyle.Bold);
            this.lblFilter.Location = new System.Drawing.Point(2, 13);
            this.lblFilter.Name = "lblFilter";
            this.lblFilter.Size = new System.Drawing.Size(35, 17);
            this.lblFilter.TabIndex = 0;
            this.lblFilter.Text = "Lọc:";
            // 
            // cboFilterType
            // 
            this.cboFilterType.DropDownStyle = System.Windows.Forms.ComboBoxStyle.DropDownList;
            this.cboFilterType.FlatStyle = System.Windows.Forms.FlatStyle.Flat;
            this.cboFilterType.Font = new System.Drawing.Font("Segoe UI", 9.5F);
            this.cboFilterType.FormattingEnabled = true;
            this.cboFilterType.Items.AddRange(new object[] {
            "Tất cả giao dịch",
            "Rút tiền",
            "Chuyển khoản",
            "Nhận chuyển khoản"});
            this.cboFilterType.Location = new System.Drawing.Point(40, 9);
            this.cboFilterType.Name = "cboFilterType";
            this.cboFilterType.Size = new System.Drawing.Size(165, 24);
            this.cboFilterType.TabIndex = 1;
            // 
            // lblSelectCount
            // 
            this.lblSelectCount.AutoSize = true;
            this.lblSelectCount.Font = new System.Drawing.Font("Segoe UI", 9.5F, System.Drawing.FontStyle.Bold);
            this.lblSelectCount.Location = new System.Drawing.Point(215, 13);
            this.lblSelectCount.Name = "lblSelectCount";
            this.lblSelectCount.Size = new System.Drawing.Size(140, 17);
            this.lblSelectCount.TabIndex = 2;
            this.lblSelectCount.Text = "Đã chọn 0 / 0 để in";
            // 
            // btnSelectAll
            // 
            this.btnSelectAll.Anchor = ((System.Windows.Forms.AnchorStyles)((System.Windows.Forms.AnchorStyles.Top | System.Windows.Forms.AnchorStyles.Right)));
            this.btnSelectAll.Cursor = System.Windows.Forms.Cursors.Hand;
            this.btnSelectAll.FlatStyle = System.Windows.Forms.FlatStyle.Flat;
            this.btnSelectAll.Font = new System.Drawing.Font("Segoe UI", 9F, System.Drawing.FontStyle.Bold);
            this.btnSelectAll.Location = new System.Drawing.Point(400, 7);
            this.btnSelectAll.Name = "btnSelectAll";
            this.btnSelectAll.Size = new System.Drawing.Size(92, 28);
            this.btnSelectAll.TabIndex = 3;
            this.btnSelectAll.Text = "Chọn tất cả";
            // 
            // btnUnselectAll
            // 
            this.btnUnselectAll.Anchor = ((System.Windows.Forms.AnchorStyles)((System.Windows.Forms.AnchorStyles.Top | System.Windows.Forms.AnchorStyles.Right)));
            this.btnUnselectAll.Cursor = System.Windows.Forms.Cursors.Hand;
            this.btnUnselectAll.FlatStyle = System.Windows.Forms.FlatStyle.Flat;
            this.btnUnselectAll.Font = new System.Drawing.Font("Segoe UI", 9F, System.Drawing.FontStyle.Bold);
            this.btnUnselectAll.Location = new System.Drawing.Point(498, 7);
            this.btnUnselectAll.Name = "btnUnselectAll";
            this.btnUnselectAll.Size = new System.Drawing.Size(90, 28);
            this.btnUnselectAll.TabIndex = 4;
            this.btnUnselectAll.Text = "Bỏ chọn";
            // 
            // pnlTableCard
            // 
            this.pnlTableCard.BorderStyle = System.Windows.Forms.BorderStyle.FixedSingle;
            this.pnlTableCard.Controls.Add(this.dgvHistory);
            this.pnlTableCard.Dock = System.Windows.Forms.DockStyle.Fill;
            this.pnlTableCard.Location = new System.Drawing.Point(16, 118);
            this.pnlTableCard.Name = "pnlTableCard";
            this.pnlTableCard.Padding = new System.Windows.Forms.Padding(4);
            this.pnlTableCard.Size = new System.Drawing.Size(590, 336);
            this.pnlTableCard.TabIndex = 3;
            // 
            // dgvHistory
            // 
            this.dgvHistory.AllowUserToAddRows = false;
            this.dgvHistory.AllowUserToDeleteRows = false;
            this.dgvHistory.AllowUserToResizeRows = false;
            this.dgvHistory.AutoSizeColumnsMode = System.Windows.Forms.DataGridViewAutoSizeColumnsMode.Fill;
            this.dgvHistory.BorderStyle = System.Windows.Forms.BorderStyle.None;
            this.dgvHistory.CellBorderStyle = System.Windows.Forms.DataGridViewCellBorderStyle.SingleHorizontal;
            this.dgvHistory.ColumnHeadersBorderStyle = System.Windows.Forms.DataGridViewHeaderBorderStyle.None;
            headerStyle.Alignment = System.Windows.Forms.DataGridViewContentAlignment.MiddleCenter;
            headerStyle.Font = new System.Drawing.Font("Segoe UI", 10F, System.Drawing.FontStyle.Bold, System.Drawing.GraphicsUnit.Point);
            headerStyle.WrapMode = System.Windows.Forms.DataGridViewTriState.True;
            this.dgvHistory.ColumnHeadersDefaultCellStyle = headerStyle;
            this.dgvHistory.ColumnHeadersHeight = 40;
            this.dgvHistory.ColumnHeadersHeightSizeMode = System.Windows.Forms.DataGridViewColumnHeadersHeightSizeMode.DisableResizing;
            this.dgvHistory.Columns.AddRange(new System.Windows.Forms.DataGridViewColumn[] {
            this.colSelect,
            this.colMaGD,
            this.colTime,
            this.colType,
            this.colAmount,
            this.colBalanceAfter,
            this.colStatus});
            cellStyle.Alignment = System.Windows.Forms.DataGridViewContentAlignment.MiddleLeft;
            cellStyle.Font = new System.Drawing.Font("Segoe UI", 9.5F, System.Drawing.FontStyle.Regular, System.Drawing.GraphicsUnit.Point);
            cellStyle.Padding = new System.Windows.Forms.Padding(6, 0, 6, 0);
            cellStyle.WrapMode = System.Windows.Forms.DataGridViewTriState.False;
            this.dgvHistory.DefaultCellStyle = cellStyle;
            this.dgvHistory.Dock = System.Windows.Forms.DockStyle.Fill;
            this.dgvHistory.EnableHeadersVisualStyles = false;
            this.dgvHistory.Location = new System.Drawing.Point(4, 4);
            this.dgvHistory.Name = "dgvHistory";
            this.dgvHistory.RowHeadersVisible = false;
            this.dgvHistory.RowTemplate.Height = 38;
            this.dgvHistory.SelectionMode = System.Windows.Forms.DataGridViewSelectionMode.FullRowSelect;
            this.dgvHistory.Size = new System.Drawing.Size(580, 326);
            this.dgvHistory.TabIndex = 0;
            // 
            // colSelect
            // 
            this.colSelect.AutoSizeMode = System.Windows.Forms.DataGridViewAutoSizeColumnMode.None;
            this.colSelect.HeaderText = "In";
            this.colSelect.Name = "colSelect";
            this.colSelect.Width = 42;
            // 
            // colMaGD
            // 
            this.colMaGD.FillWeight = 13F;
            this.colMaGD.HeaderText = "Mã GD";
            this.colMaGD.Name = "colMaGD";
            this.colMaGD.ReadOnly = true;
            // 
            // colTime
            // 
            this.colTime.FillWeight = 17F;
            this.colTime.HeaderText = "Thời gian";
            this.colTime.Name = "colTime";
            this.colTime.ReadOnly = true;
            // 
            // colType
            // 
            this.colType.FillWeight = 23F;
            this.colType.HeaderText = "Loại giao dịch";
            this.colType.Name = "colType";
            this.colType.ReadOnly = true;
            // 
            // colAmount
            // 
            this.colAmount.FillWeight = 18F;
            this.colAmount.HeaderText = "Số tiền";
            this.colAmount.Name = "colAmount";
            this.colAmount.ReadOnly = true;
            // 
            // colBalanceAfter
            // 
            this.colBalanceAfter.FillWeight = 18F;
            this.colBalanceAfter.HeaderText = "Số dư sau GD";
            this.colBalanceAfter.Name = "colBalanceAfter";
            this.colBalanceAfter.ReadOnly = true;
            // 
            // colStatus
            // 
            this.colStatus.FillWeight = 12F;
            this.colStatus.HeaderText = "Trạng thái";
            this.colStatus.Name = "colStatus";
            this.colStatus.ReadOnly = true;
            // 
            // pnlBottomBar
            // 
            this.pnlBottomBar.Controls.Add(this.btnHistoryBack);
            this.pnlBottomBar.Controls.Add(this.btnPrintReceipt);
            this.pnlBottomBar.Dock = System.Windows.Forms.DockStyle.Bottom;
            this.pnlBottomBar.Location = new System.Drawing.Point(16, 454);
            this.pnlBottomBar.Name = "pnlBottomBar";
            this.pnlBottomBar.Size = new System.Drawing.Size(590, 66);
            this.pnlBottomBar.TabIndex = 4;
            // 
            // btnHistoryBack
            // 
            this.btnHistoryBack.Anchor = ((System.Windows.Forms.AnchorStyles)((System.Windows.Forms.AnchorStyles.Top | System.Windows.Forms.AnchorStyles.Left)));
            this.btnHistoryBack.Cursor = System.Windows.Forms.Cursors.Hand;
            this.btnHistoryBack.FlatAppearance.BorderSize = 0;
            this.btnHistoryBack.FlatStyle = System.Windows.Forms.FlatStyle.Flat;
            this.btnHistoryBack.Font = new System.Drawing.Font("Segoe UI", 10.5F, System.Drawing.FontStyle.Bold, System.Drawing.GraphicsUnit.Point);
            this.btnHistoryBack.Location = new System.Drawing.Point(0, 12);
            this.btnHistoryBack.Name = "btnHistoryBack";
            this.btnHistoryBack.Size = new System.Drawing.Size(185, 44);
            this.btnHistoryBack.TabIndex = 0;
            this.btnHistoryBack.Text = "QUAY LẠI MENU";
            this.btnHistoryBack.UseVisualStyleBackColor = false;
            // 
            // btnPrintReceipt
            // 
            this.btnPrintReceipt.Anchor = ((System.Windows.Forms.AnchorStyles)((System.Windows.Forms.AnchorStyles.Top | System.Windows.Forms.AnchorStyles.Right)));
            this.btnPrintReceipt.Cursor = System.Windows.Forms.Cursors.Hand;
            this.btnPrintReceipt.FlatAppearance.BorderSize = 0;
            this.btnPrintReceipt.FlatStyle = System.Windows.Forms.FlatStyle.Flat;
            this.btnPrintReceipt.Font = new System.Drawing.Font("Segoe UI", 10.5F, System.Drawing.FontStyle.Bold, System.Drawing.GraphicsUnit.Point);
            this.btnPrintReceipt.Location = new System.Drawing.Point(365, 12);
            this.btnPrintReceipt.Name = "btnPrintReceipt";
            this.btnPrintReceipt.Size = new System.Drawing.Size(225, 44);
            this.btnPrintReceipt.TabIndex = 1;
            this.btnPrintReceipt.Text = "IN BIÊN LAI / SAO KÊ";
            this.btnPrintReceipt.UseVisualStyleBackColor = false;
            // 
            // UcScreenHistory
            // 
            this.AutoScaleDimensions = new System.Drawing.SizeF(7F, 15F);
            this.AutoScaleMode = System.Windows.Forms.AutoScaleMode.Font;
            this.Controls.Add(this.pnlTableCard);
            this.Controls.Add(this.pnlFilterBar);
            this.Controls.Add(this.lblHistoryAcc);
            this.Controls.Add(this.lblHistoryTitle);
            this.Controls.Add(this.pnlBottomBar);
            this.Name = "UcScreenHistory";
            this.Padding = new System.Windows.Forms.Padding(16, 12, 16, 12);
            this.Size = new System.Drawing.Size(622, 532);
            this.pnlFilterBar.ResumeLayout(false);
            this.pnlFilterBar.PerformLayout();
            this.pnlTableCard.ResumeLayout(false);
            ((System.ComponentModel.ISupportInitialize)(this.dgvHistory)).EndInit();
            this.pnlBottomBar.ResumeLayout(false);
            this.ResumeLayout(false);
        }

        #endregion

        private System.Windows.Forms.Label lblHistoryTitle;
        private System.Windows.Forms.Label lblHistoryAcc;
        private System.Windows.Forms.Panel pnlFilterBar;
        private System.Windows.Forms.Label lblFilter;
        private System.Windows.Forms.ComboBox cboFilterType;
        private System.Windows.Forms.Label lblSelectCount;
        private System.Windows.Forms.Button btnSelectAll;
        private System.Windows.Forms.Button btnUnselectAll;
        private System.Windows.Forms.Panel pnlTableCard;
        private System.Windows.Forms.DataGridView dgvHistory;
        private System.Windows.Forms.DataGridViewCheckBoxColumn colSelect;
        private System.Windows.Forms.DataGridViewTextBoxColumn colMaGD;
        private System.Windows.Forms.DataGridViewTextBoxColumn colTime;
        private System.Windows.Forms.DataGridViewTextBoxColumn colType;
        private System.Windows.Forms.DataGridViewTextBoxColumn colAmount;
        private System.Windows.Forms.DataGridViewTextBoxColumn colBalanceAfter;
        private System.Windows.Forms.DataGridViewTextBoxColumn colStatus;
        private System.Windows.Forms.Panel pnlBottomBar;
        private System.Windows.Forms.Button btnHistoryBack;
        private System.Windows.Forms.Button btnPrintReceipt;
    }
}
