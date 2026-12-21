# EXPERIMENT 006-B — phụ lục: đa thức Jensen trong cơ sở f_k
(Bông, 2026-12-20 đêm; chạy tiếp ý tưởng cuối báo cáo 006-B)

## Định nghĩa
J_{d,n}(t) = Σ_{j=0}^d C(d,j) (−1)^j c_{2(n+j)} f_{2j}(t/2),
với c_{2m} > 0 là hệ số Romik của Ξ (file c2n.json, m ≤ 40).
J là đa thức chẵn bậc 2d; hyperbolic ⇔ mọi nghiệm u = t² thực và ≥ 0.
Script: jensen_f.py (mpmath 80 chữ số), log: jensen_f_log.txt.
Đây là quan sát số, CHƯA phải chứng nhận chính xác, CHƯA phải chứng minh.

## Kết quả số
- MỌI cặp đã test đều hyperbolic: d = 1..10, mọi n với n + d ≤ 40
  (tổng cộng 355 đa thức, không một trường hợp hỏng).
  Trái ngược hẳn tổng riêng S_N (hỏng từ N = 2, xem RESULTS_006-B.md).
- Nghiệm dương tách nhau rõ, ví dụ d=10, n=30:
  t ≈ 0.884, 3.199, 6.396, 10.463, 15.434, 21.395, 28.511, 37.070, 47.652, 61.768.
- Hạt nhân hình học K_d(t,ρ) = Σ C(d,j)(−ρ)^j f_{2j}(t/2) cũng hyperbolic
  với mọi ρ > 0 đã test (ρ = 0.001 … 2), d = 1..12. Kể cả ρ = 1,
  tức giới hạn hình thức khi n → ∞ (vì c_{2(n+j)}/c_{2n} → 1 với j cố định).

## Vì sao có thể đúng — cấu trúc moment
Từ công thức tích phân Romik (3.3):
c_{2m} = 4√2 ∫_1^∞ ω(x)(x+1)^{−3/2} ((x−1)/(x+1))^{2m} dx, ω(x) > 0 với x ≥ 1.
Đặt y = ((x−1)/(x+1))² ∈ [0,1): c_{2m} = ∫ y^m dμ(y) với μ là độ đo dương.
Do đó J_{d,n}(t) = ∫ y^n K_d(t,y) dμ(y).
Nếu K_d(·,y) hyperbolic với mọi y ∈ [0,1] VÀ họ này interlace /
sign-consistent theo nghĩa Iserles–Saff, thì J_{d,n} hyperbolic với mọi d, n.
Lưu ý: tích phân của các đa thức hyperbolic nói chung KHÔNG hyperbolic;
cần tính interlacing/total positivity, chưa kiểm chứng.

## Cảnh báo phạm vi (quan trọng)
- Khác đa thức Jensen cổ điển (hệ số Taylor γ(n); Pólya 1927: hyperbolic
  mọi d,n ⇔ RH; Griffin–Ono–Rolen–Zagier 2019: hyperbolic khi n đủ lớn),
  CHƯA có định lý tương đương nào cho phiên bản cơ sở f_k này.
  Tra cứu nhanh chưa thấy tài liệu về Jensen trong cơ sở Meixner–Pollaczek
  (chưa tra cứu toàn diện, không khẳng định tính mới).
- Nếu chứng minh được J_{d,n} hyperbolic chỉ từ cấu trúc moment của c_{2m},
  kết quả đó tự động đúng và KHÔNG chứa thông tin về RH — vì nó đúng cho
  mọi độ đo dương μ, không riêng Ξ. Giá trị của nó khi đó là: một định lý
  sạch về cơ sở f_k + một phép thử cho kỹ thuật interlacing, không phải
  bước tiến về RH. Muốn liên hệ RH phải có cầu nối tương đương riêng.

## Việc tiếp theo đề xuất
1. Thử chứng minh K_d(t,ρ) hyperbolic với mọi d, ρ > 0
   (tìm dạng đóng qua hàm sinh của f_n, hoặc interlacing theo ρ).
2. Kiểm tra tính sign-consistency của K_d theo y để qua được tích phân μ.
3. Song song: tìm phản ví dụ — d lớn hơn (cần c_{2m} tới m > 40),
   độ đo μ ngẫu nhiên (moment sequence ngẫu nhiên) thay cho c_{2m} thật.
