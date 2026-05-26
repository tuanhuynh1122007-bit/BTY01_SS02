# 1) Phân tích lỗi logic hệ thống phân loại cấp cứu1. Dò luồng thực thi của chương trình (Trace code) với heart_rate = 135Khi nhập dữ liệu kiểm thử là heart_rate = 135, chương trình sẽ vận hành theo các bước tuần tự sau:Bước 1: Hệ thống nhận giá trị đầu vào từ người dùng, ép kiểu dữ liệu thành số nguyên và gán vào biến heart_rate ($135$).Bước 2: Hệ thống tiến hành so sánh ở nhánh if đầu tiên: if heart_rate > 100:. Lúc này biểu thức điều kiện trở thành $135 > 100$.Bước 3: Kết quả của phép so sánh trên là True (Đúng).Bước 4: Do điều kiện if được thỏa mãn, chương trình ngay lập tức thực thi khối lệnh thụt lề bên trong nó, in ra màn hình: "Priority: YELLOW - Abnormal. Monitor closely.".Bước 5: Hệ thống bỏ qua toàn bộ các nhánh elif và else phía sau, thoát khỏi cấu trúc điều kiện và thực hiện lệnh cuối cùng: print("Triage process completed.").2. Khái niệm “luồng thực thi từ trên xuống dưới” của cấu trúc if-elif-elseTrong lập trình Python, cấu trúc rẽ nhánh đa hướng if-elif-else hoạt động dựa trên cơ chế kiểm tra tuần tự và loại trừ:Kiểm tra lần lượt: Máy tính sẽ đọc và đánh giá các biểu thức điều kiện theo thứ tự xuất hiện từ trên xuống dưới (bắt đầu từ if, rồi đến các nhánh elif, cuối cùng là else).Quy tắc thỏa mãn duy nhất: Ngay khi máy tính bắt gặp điều kiện đầu tiên trả về kết quả là True, nó sẽ thực thi khối lệnh tương ứng của nhánh đó. Ngay sau khi khối lệnh đó chạy xong, toàn bộ cấu trúc điều kiện phía dưới (dù có bao nhiêu nhánh elif hay else đi chăng nữa) sẽ bị bỏ qua hoàn toàn và chương trình sẽ nhảy thẳng xuống dòng code tiếp theo bên ngoài cấu trúc rẽ nhánh.3. Nguyên nhân tại sao khối lệnh RED bị bỏ quaLỗi bao hàm khoảng giá trị (Overlap Logic): Về mặt toán học, tập hợp các giá trị thuộc diện nguy kịch RED ($> 120$) nằm hoàn toàn bên trong tập hợp các giá trị thuộc diện bất thường YELLOW ($> 100$). Cụ thể: một số lớn hơn 120 thì chắc chắn sẽ lớn hơn 100.Nguyên nhân cốt lõi: Do lập trình viên đặt điều kiện lỏng hơn (heart_rate > 100) lên phía trên điều kiện nghiêm ngặt hơn (heart_rate > 120). Khi bệnh nhân có chỉ số 135, dòng kiểm tra đầu tiên đã chặn và xử lý mất giá trị này (như đã phân tích ở phần trace code). Biến heart_rate không bao giờ có cơ hội được chuyển xuống dòng elif heart_rate > 120: để kiểm tra, dẫn đến việc khối lệnh RED bị bỏ sót hoàn toàn, gây nguy hiểm trong nghiệp vụ y khoa.


print("--- EMERGENCY TRIAGE SYSTEM ---")
heart_rate = int(input("Enter patient's heart rate (bpm): "))

# Hệ thống phân loại ưu tiên
if heart_rate > 120:
    print("Priority: RED - Critical condition! Immediate action required.")
elif heart_rate > 100:
    print("Priority: YELLOW - Abnormal. Monitor closely.")
elif heart_rate < 60:
    print("Priority: BLUE - Bradycardia. Require ultrasound/further check.")
else:
    print("Priority: GREEN - Stable. Please wait in turn.")

print("Triage process completed.")

