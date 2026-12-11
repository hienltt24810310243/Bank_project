using System;
using System.Net.Sockets;
using System.Text;
using Bank.Common;

namespace Bank.Client
{
    /// <summary>
    /// Lớp chuyên trách gửi/nhận gói tin Socket TCP từ cây ATM lên Server Ngân hàng.
    /// Tự động fallback gọi trực tiếp DatabaseHelper (SQL Server) nếu Server Socket chưa bật (giống bản Java).
    /// </summary>
    public static class AtmClientSocket
    {
        // Địa chỉ IP của Server (127.0.0.1 nếu chạy cùng máy, hoặc IP Radmin VPN khi chạy khác máy)
        public static string ServerIp = "127.0.0.1";
        public static int ServerPort = 8888;

        /// <summary>
        /// Gửi một gói lệnh lên Server và nhận chuỗi phản hồi về.
        /// Nếu Server chưa bật, tự động fallback xử lý trực tiếp qua DatabaseHelper.
        /// </summary>
        public static string SendCommand(string command)
        {
            try
            {
                using (TcpClient client = new TcpClient())
                {
                    // Chờ kết nối tối đa 1.2 giây, nếu Server chưa bật sẽ chuyển sang fallback ngay
                    var result = client.BeginConnect(ServerIp, ServerPort, null, null);
                    bool success = result.AsyncWaitHandle.WaitOne(TimeSpan.FromMilliseconds(1200));

                    if (!success || !client.Connected)
                    {
                        return ExecuteLocalFallback(command);
                    }

                    client.EndConnect(result);

                    // 1. Gửi lệnh đi (mã hóa UTF-8 tiếng Việt)
                    NetworkStream stream = client.GetStream();
                    byte[] data = Encoding.UTF8.GetBytes(command);
                    stream.Write(data, 0, data.Length);

                    // 2. Chờ Server phản hồi kết quả về
                    byte[] buffer = new byte[65536];
                    int bytesRead = stream.Read(buffer, 0, buffer.Length);

                    if (bytesRead > 0)
                    {
                        return Encoding.UTF8.GetString(buffer, 0, bytesRead);
                    }
                    else
                    {
                        return "ERROR|Server không trả về dữ liệu!";
                    }
                }
            }
            catch
            {
                return ExecuteLocalFallback(command);
            }
        }

        /// <summary>
        /// Cơ chế dự phòng (Fallback): Gọi trực tiếp DatabaseHelper tới SQL Server khi Server Socket chưa bật
        /// </summary>
        private static string ExecuteLocalFallback(string command)
        {
            try
            {
                string[] parts = command.Split('|');
                string action = parts[0].Trim().ToUpperInvariant();

                switch (action)
                {
                    case "LOGIN":
                        {
                            if (parts.Length < 3)
                                return "LOGIN_FAIL|Dữ liệu đăng nhập không hợp lệ!";

                            string soThe = parts[1].Trim();
                            string pin = parts[2].Trim();
                            string maAtm = parts.Length > 3 ? parts[3].Trim() : "ATM01";

                            var terminals = DatabaseHelper.LayDanhSachMayATM();
                            var thisAtm = terminals.Find(x => x.MaATM.Equals(maAtm, StringComparison.OrdinalIgnoreCase));
                            if (thisAtm != null && (thisAtm.TrangThai == "Bảo trì" || thisAtm.TrangThai == "Maintenance"))
                            {
                                return "LOGIN_FAIL|Cây ATM này đang trong thời gian bảo trì kỹ thuật. Quý khách vui lòng giao dịch tại trạm khác!";
                            }

                            AccountDTO acc = DatabaseHelper.KiemTraDangNhap(soThe, pin);
                            return acc.ThanhCong
                                ? $"LOGIN_SUCCESS|{acc.HoTen}|{acc.SoDu}|{acc.SoTaiKhoan}"
                                : $"LOGIN_FAIL|{acc.ThongBao}";
                        }

                    case "WITHDRAW":
                        {
                            if (parts.Length < 3)
                                return "WITHDRAW_FAIL|Dữ liệu rút tiền không hợp lệ!";

                            string soTheRut = parts[1].Trim();
                            if (!decimal.TryParse(parts[2].Trim(), out decimal soTienRut))
                                return "WITHDRAW_FAIL|Số tiền rút không hợp lệ!";

                            string maAtm = parts.Length > 3 ? parts[3].Trim() : "ATM01";
                            var ketQuaRut = DatabaseHelper.RutTien(soTheRut, soTienRut, maAtm);
                            return ketQuaRut.Success
                                ? $"WITHDRAW_SUCCESS|{soTienRut}|{ketQuaRut.SoDuMoi}"
                                : $"WITHDRAW_FAIL|{ketQuaRut.ThongBao}";
                        }

                    case "HISTORY":
                        {
                            if (parts.Length < 2)
                                return "HISTORY_FAIL|Thiếu số tài khoản!";

                            string stkHistory = parts[1].Trim();
                            var listGD = DatabaseHelper.LayLichSuGiaoDich(stkHistory);
                            if (listGD == null || listGD.Count == 0)
                                return "HISTORY_EMPTY";

                            var sbHistory = new StringBuilder("HISTORY_SUCCESS|");
                            for (int i = 0; i < listGD.Count; i++)
                            {
                                var gd = listGD[i];
                                sbHistory.Append($"{gd.ThoiGian}#{gd.LoaiGiaoDich}#{gd.SoTien}#{gd.TrangThai}#{gd.MaGD}#{gd.SoDuSauGD}");
                                if (i < listGD.Count - 1) sbHistory.Append(";");
                            }
                            return sbHistory.ToString();
                        }

                    case "CHECK_ACCOUNT":
                        {
                            if (parts.Length < 2)
                                return "CHECK_ACCOUNT_FAIL|Vui lòng nhập số tài khoản!";

                            var checkResult = DatabaseHelper.KiemTraTaiKhoan(parts[1].Trim());
                            return checkResult.Success
                                ? $"CHECK_ACCOUNT_SUCCESS|{checkResult.HoTen}"
                                : $"CHECK_ACCOUNT_FAIL|{checkResult.ThongBao}";
                        }

                    case "TRANSFER":
                        {
                            if (parts.Length < 5)
                                return "TRANSFER_FAIL|Dữ liệu chuyển khoản không hợp lệ!";

                            string stkGui = parts[1].Trim();
                            string stkNhan = parts[2].Trim();
                            if (!decimal.TryParse(parts[3].Trim(), out decimal soTienChuyen))
                                return "TRANSFER_FAIL|Số tiền chuyển không hợp lệ!";

                            string noiDung = parts[4].Trim();
                            string maAtm = parts.Length > 5 ? parts[5].Trim() : "ATM01";
                            var ketQuaChuyen = DatabaseHelper.ChuyenKhoan(stkGui, stkNhan, soTienChuyen, noiDung, maAtm);
                            return ketQuaChuyen.Success
                                ? $"TRANSFER_SUCCESS|{soTienChuyen}|{ketQuaChuyen.SoDuMoi}"
                                : $"TRANSFER_FAIL|{ketQuaChuyen.ThongBao}";
                        }

                    case "CHANGE_PIN":
                        {
                            if (parts.Length < 4)
                                return "CHANGE_PIN_FAIL|Dữ liệu đổi PIN không hợp lệ!";

                            var resPin = DatabaseHelper.DoiMaPIN(parts[1].Trim(), parts[2].Trim(), parts[3].Trim());
                            return resPin.Success
                                ? $"CHANGE_PIN_SUCCESS|{resPin.ThongBao}"
                                : $"CHANGE_PIN_FAIL|{resPin.ThongBao}";
                        }

                    default:
                        return "ERROR|Không thể kết nối tới Server Ngân hàng!";
                }
            }
            catch (Exception ex)
            {
                return $"ERROR|Lỗi kết nối CSDL cục bộ: {ex.Message}";
            }
        }

        /// <summary>
        /// Gửi gói tin ĐĂNG KÝ cây ATM với Server
        /// </summary>
        public static (bool Success, string Status) RegisterAtm(string atmId, string name)
        {
            string res = SendCommandDirect($"REGISTER_ATM|{atmId}|{name}");
            if (res.StartsWith("REGISTER_SUCCESS|"))
            {
                string[] parts = res.Split('|');
                string status = parts.Length > 2 ? parts[2] : "Online";
                return (true, status);
            }
            return (false, "Offline");
        }

        /// <summary>
        /// Gửi gói tin NHỊP TIM (Heartbeat) định kỳ lên Server để báo cây vẫn sống
        /// </summary>
        public static (bool Connected, bool IsMaintenance) SendHeartbeat(string atmId)
        {
            string res = SendCommandDirect($"HEARTBEAT|{atmId}");
            if (res.StartsWith("HEARTBEAT_ACK|"))
            {
                string[] parts = res.Split('|');
                bool isMaint = parts.Length > 2 && parts[2].Trim().Equals("MAINTENANCE", StringComparison.OrdinalIgnoreCase);
                return (true, isMaint);
            }
            return (false, false);
        }

        private static string SendCommandDirect(string command)
        {
            try
            {
                using (TcpClient client = new TcpClient())
                {
                    var result = client.BeginConnect(ServerIp, ServerPort, null, null);
                    bool success = result.AsyncWaitHandle.WaitOne(TimeSpan.FromMilliseconds(1000));
                    if (!success || !client.Connected) return "ERROR";
                    client.EndConnect(result);

                    NetworkStream stream = client.GetStream();
                    byte[] data = Encoding.UTF8.GetBytes(command);
                    stream.Write(data, 0, data.Length);

                    byte[] buffer = new byte[1024];
                    int bytesRead = stream.Read(buffer, 0, buffer.Length);
                    return bytesRead > 0 ? Encoding.UTF8.GetString(buffer, 0, bytesRead) : "ERROR";
                }
            }
            catch
            {
                return "ERROR";
            }
        }
    }
}
