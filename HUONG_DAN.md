# Phước Lộc v16

Mở Phuoc_Loc.html bằng Edge để xem bản chụp dữ liệu ngày 29/12/2026. Bản này hoạt động độc lập, có cả kỳ 03/01/2027 để xem trước. Mở menu ngày để kiểm tra kỳ 27/12. Bảng số tham khảo không có lợi thế trúng thưởng đã được chứng minh.

## Cài đặt web

Bản phát hành web trong docs hiển thị kỳ 27/12/2026 cho tới khi tác vụ thứ Bảy cập nhật. Lịch chỉ hoạt động khi triển khai. Kho công khai làm lộ toàn bộ tệp, gồm cả pending.json trước giờ hiển thị trên ứng dụng. Chỉ đăng khi đồng ý công khai. Không đưa bản HTML xem trước hoặc dữ liệu cá nhân vào kho. Không đăng ký runner trả phí.

1. Tạo kho GitHub công khai với nhánh main. Đưa nội dung gói mã nguồn vào thư mục gốc, gồm cả .github/workflows/weekly.yml. Nếu dùng GitHub Desktop, giải nén vào thư mục kho, commit và push.
2. Ở Settings → Pages → Source chọn GitHub Actions. Cho phép GitHub Actions ghi vào nhánh main và triển khai Pages. Mở Actions → Phuoc Loc → Run workflow. Xem URL ở bước deploy. Có thể chạy thủ công sau 19 giờ Chủ nhật để lấy kết quả hoặc sau 15 giờ thứ Bảy để thử lại khi trễ.
3. Mở URL HTTPS bằng Edge trên máy tính hoặc Chrome trên Android, chọn cài ứng dụng trong menu trình duyệt. Hai thiết bị cùng đọc dữ liệu trên Pages. Lần đầu cần mạng. Nếu mất mạng, phiên bản đã lưu có thể cũ, hãy kiểm tra ngày.

## Vận hành

Giờ Việt Nam. Chủ nhật 19h và 21h, thứ Hai và thứ Sáu 08h20 để thử lại. Thứ Bảy 15h và 15h30 để công bố. GitHub có thể chạy trễ. Nếu cả hai lượt công bố đều thất bại, chạy thủ công trong chiều tối thứ Bảy. Nhật ký trong Actions. Bộ nhớ đệm khi lỗi chỉ hỗ trợ khôi phục nếu lưu được và chưa hết hạn.

Máy Linux có Python 3.12, g++ hỗ trợ C++17. Cài numpy scipy lxml pyyaml. Chạy python test.py trên bản bàn giao, python -m http.server 8000 -d docs để xem tại http://localhost:8000. Chạy python weekly.py từ thư mục gốc để xử lý theo ngày thực. Mô phỏng tiếp từ state nếu còn. Khi nguồn đổi cấu trúc, quá trình sẽ dừng để tránh nhập nhầm. Có thể dùng python update.py --date YYYY-MM-DD --input FILE.csv với một kỳ đủ 54 dòng theo history.csv, đúng Chủ nhật tiếp theo, rồi chạy python weekly.py.

## Kiểm toán

Kỳ 27/12/2026 nhập từ bảng Minh Ngọc truy xuất qua tìm kiếm. Bản lưu dự báo cũ không có xác thực thời điểm công bố. 920 kỳ gồm 49.680 dòng. fit.py học tuần tự, tối ưu trọng số trên 138 kỳ trước 138 kỳ kiểm tra cuối. Dùng phân bố đều nếu cận trên xấp xỉ 95% của chênh lệch Log Loss theo kỳ chưa âm. Đây là quy tắc thận trọng, các cửa sổ kiểm tra hằng tuần có chồng lấn.

C++ một luồng sinh từng bộ số, lưu mỗi 100 triệu lượt. Phân bố đều dùng một từ 64 bit mỗi vòng, phân bố có trọng số dùng bảng tra 16 bit từng chữ số. Chọn bộ xuất hiện nhiều nhất chưa trùng, hòa chọn giá trị nhỏ hơn. Khi đồng xác suất, thứ hạng phản ánh nhiễu mô phỏng. logs chứa nhật ký, pending.json có tổng và mã kiểm tra SHA-256 từng tệp bộ đếm. Tái tạo bộ đếm từ thư mục gốc bằng python run.py --state state/2027-01-03 với bảng xác suất bàn giao. Không dùng lại thư mục state nếu thay mã hoặc xác suất.
Để chạy cục bộ, giải nén history.csv.gz thành history.csv trước khi xử lý.
