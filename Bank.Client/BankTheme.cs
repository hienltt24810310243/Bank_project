using System;
using System.Drawing;
using System.Drawing.Drawing2D;
using System.Windows.Forms;

namespace Bank.Client
{
    /// <summary>
    /// Unified Fintech Pastel Pink &amp; White Design System (inspired by design-taste-frontend).
    /// Ensures one cohesive palette, equal edges, subtle hover micro-interactions,
    /// responsive centering on maximize, and GDI+ vector icons (no broken Unicode boxes).
    /// </summary>
    public static class BankTheme
    {
        public static readonly Color Bezel        = Color.FromArgb(255, 224, 236); // #FFE0EC
        public static readonly Color ScreenBg     = Color.FromArgb(255, 248, 251); // #FFF8FB
        public static readonly Color CardBg       = Color.White;                   // #FFFFFF
        public static readonly Color TileBg       = Color.FromArgb(255, 232, 242); // #FFE8F2
        public static readonly Color TileHover    = Color.FromArgb(255, 214, 231); // #FFD6E7
        public static readonly Color BorderPink   = Color.FromArgb(249, 168, 212); // #F9A8D4
        public static readonly Color PrimaryPink  = Color.FromArgb(236, 72, 153);  // #EC4899
        public static readonly Color PrimaryHover = Color.FromArgb(219, 39, 119);  // #DB2777
        public static readonly Color TitleRose    = Color.FromArgb(157, 23, 77);   // #9D174D
        public static readonly Color DarkInk      = Color.FromArgb(80, 7, 36);     // #500724
        public static readonly Color MutedInk     = Color.FromArgb(131, 88, 108);  // #83586C
        public static readonly Color DangerRose   = Color.FromArgb(244, 63, 94);   // #F43F5E
        public static readonly Color DangerHover  = Color.FromArgb(225, 29, 72);   // #E11D48
        public static readonly Color ClearYellow  = Color.FromArgb(254, 240, 138); // #FEF08A
        public static readonly Color SuccessGreen = Color.FromArgb(5, 150, 105);   // #059669
        public static readonly Color SuccessBg    = Color.FromArgb(236, 253, 245); // #ECFDF5
        public static readonly Color WarningAmber = Color.FromArgb(217, 119, 6);   // #D97706
        public static readonly Color DangerBg     = Color.FromArgb(255, 241, 242); // #FFF1F2

        public static void StylePrimaryButton(Button btn)
        {
            btn.FlatStyle = FlatStyle.Flat;
            btn.FlatAppearance.BorderSize = 0;
            btn.FlatAppearance.MouseOverBackColor = PrimaryHover;
            btn.FlatAppearance.MouseDownBackColor = TitleRose;
            btn.BackColor = PrimaryPink;
            btn.ForeColor = Color.White;
            btn.Cursor = Cursors.Hand;
            btn.UseVisualStyleBackColor = false;
        }

        public static void StyleSecondaryButton(Button btn)
        {
            btn.FlatStyle = FlatStyle.Flat;
            btn.FlatAppearance.BorderSize = 1;
            btn.FlatAppearance.BorderColor = BorderPink;
            btn.FlatAppearance.MouseOverBackColor = TileHover;
            btn.FlatAppearance.MouseDownBackColor = BorderPink;
            btn.BackColor = TileBg;
            btn.ForeColor = DarkInk;
            btn.Cursor = Cursors.Hand;
            btn.UseVisualStyleBackColor = false;
        }

        public static void StyleDangerButton(Button btn)
        {
            btn.FlatStyle = FlatStyle.Flat;
            btn.FlatAppearance.BorderSize = 0;
            btn.FlatAppearance.MouseOverBackColor = DangerHover;
            btn.FlatAppearance.MouseDownBackColor = TitleRose;
            btn.BackColor = DangerRose;
            btn.ForeColor = Color.White;
            btn.Cursor = Cursors.Hand;
            btn.UseVisualStyleBackColor = false;
        }

        public static void StyleTileButton(Button btn)
        {
            btn.FlatStyle = FlatStyle.Flat;
            btn.FlatAppearance.BorderSize = 1;
            btn.FlatAppearance.BorderColor = BorderPink;
            btn.FlatAppearance.MouseOverBackColor = TileHover;
            btn.FlatAppearance.MouseDownBackColor = BorderPink;
            btn.BackColor = CardBg;
            btn.ForeColor = DarkInk;
            btn.Cursor = Cursors.Hand;
            btn.UseVisualStyleBackColor = false;
        }

        public static void StyleInputWrapper(Panel wrapper, TextBox input, Color? textColor = null)
        {
            wrapper.BackColor = CardBg;
            wrapper.BorderStyle = BorderStyle.FixedSingle;
            input.BackColor = CardBg;
            input.ForeColor = textColor ?? PrimaryHover;
            input.BorderStyle = BorderStyle.None;
        }

        public static void StyleStandaloneInput(TextBox input, Color? textColor = null)
        {
            input.BackColor = CardBg;
            input.ForeColor = textColor ?? DarkInk;
            input.BorderStyle = BorderStyle.FixedSingle;
        }

        /// <summary>
        /// Attaches a crisp anti-aliased GDI+ vector eye icon to a toggle button
        /// so it never renders as a missing-glyph square box on Windows.
        /// </summary>
        public static void AttachEyeToggle(Button btn, TextBox targetBox)
        {
            btn.Text = string.Empty;
            btn.FlatStyle = FlatStyle.Flat;
            btn.FlatAppearance.BorderSize = 0;
            btn.FlatAppearance.MouseOverBackColor = TileBg;
            btn.FlatAppearance.MouseDownBackColor = TileHover;
            btn.BackColor = CardBg;
            btn.Cursor = Cursors.Hand;
            btn.UseVisualStyleBackColor = false;

            btn.Paint += (s, e) =>
            {
                Graphics g = e.Graphics;
                g.SmoothingMode = SmoothingMode.AntiAlias;

                bool isShowing = targetBox.PasswordChar == '\0';
                Color iconColor = isShowing ? PrimaryHover : MutedInk;

                int cx = btn.Width / 2;
                int cy = btn.Height / 2;

                using var pen = new Pen(iconColor, 1.8f)
                {
                    StartCap = LineCap.Round,
                    EndCap = LineCap.Round,
                    LineJoin = LineJoin.Round
                };
                using var brush = new SolidBrush(iconColor);

                // Upper and lower eye arcs
                using var path = new GraphicsPath();
                path.AddBezier(cx - 10, cy, cx - 5, cy - 7, cx + 5, cy - 7, cx + 10, cy);
                path.AddBezier(cx + 10, cy, cx + 5, cy + 7, cx - 5, cy + 7, cx - 10, cy);
                g.DrawPath(pen, path);

                // Pupil
                g.FillEllipse(brush, cx - 3, cy - 3, 6, 6);

                // Slash when password is visible (click to hide)
                if (isShowing)
                {
                    using var slashPen = new Pen(DangerRose, 2.0f)
                    {
                        StartCap = LineCap.Round,
                        EndCap = LineCap.Round
                    };
                    g.DrawLine(slashPen, cx - 8, cy + 7, cx + 8, cy - 7);
                }
            };

            btn.Click += (s, e) =>
            {
                targetBox.PasswordChar = (targetBox.PasswordChar != '\0') ? '\0' : '●';
                btn.Invalidate();
            };
        }

        /// <summary>
        /// Centers a control horizontally and vertically within its parent container,
        /// preserving a top/bottom margin so it looks balanced when maximized.
        /// </summary>
        public static void CenterControl(Control child, int minTop = 16, int bottomReserve = 0)
        {
            if (child.Parent == null) return;
            Size parentSize = child.Parent.ClientSize;
            if (parentSize.Width <= 0 || parentSize.Height <= 0) return;

            int x = Math.Max(16, (parentSize.Width - child.Width) / 2);
            int availH = parentSize.Height - bottomReserve;
            int y = Math.Max(minTop, (availH - child.Height) / 2);
            child.Location = new Point(x, y);
        }
    }
}
