# 007-C — Đo J_γ^{d,0} gần biên hyperbolicity cỡ nào (Bông, 2026-12-21 ~00:17 ET)

Đa thức: J_γ^{d,0}(X) = Σ_j C(d,j) γ(j) X^j, γ từ exp006C/gamma.json (mpmath 60 chữ số, CHƯA bao khoảng có chứng nhận). Script: measure.py, dữ liệu: measure.json.

Định nghĩa:
- δ_d = (khoảng cách nghiệm nhỏ nhất) / (max nghiệm − min nghiệm)
- log-gap = min |log(x_{i+1}/x_i)| (mọi nghiệm âm)
- biệt thức chuẩn hóa D̂ = Π_{i<j} ((x_i−x_j)/R)², R = độ rộng dải nghiệm; báo log10 D̂ và trung bình mỗi cặp
- độ nhạy = max_{i,k} |a_k x_i^k / (x_i J'(x_i))| = % đổi nghiệm trên % đổi một hệ số
- số chữ số cần = p nhỏ nhất sao cho MỌI đa thức có hệ số trong bao tương đối 10^-p vẫn qua phép đổi dấu xen kẽ (Arb) ⇒ d nghiệm thực đơn

| d | δ_d | log-gap | log10 D̂ | /cặp | độ nhạy | chữ số cần |
|---|---|---|---|---|---|---|
| 2 | 1 | 0.541 | 0 | 0 | 3.8 | 2 |
| 4 | 0.314 | 0.284 | −3.6 | −0.60 | 77 | 4 |
| 8 | 0.124 | 0.171 | −25.8 | −0.92 | 2.5e4 | 7 |
| 12 | 0.0747 | 0.124 | −68.9 | −1.04 | 9.4e6 | 9 |
| 16 | 0.0520 | 0.0976 | −133.6 | −1.11 | 3.0e9 | 12 |
| 20 | 0.0390 | 0.0811 | −220.0 | −1.16 | 9.8e11 | 15 |
| 24 | 0.0306 | 0.0697 | −328.3 | −1.19 | 3.1e14 | 17 |
| 32 | 0.0207 | 0.0545 | −611.5 | −1.23 | 2.8e19 | 22 |
| 40 | 0.0151 | 0.0449 | −983.9 | −1.26 | 2.3e24 | 28 |
| 44 | 0.0132 | 0.0414 | −1203.8 | −1.27 | 6.4e26 | 30 |
(đầy đủ d=2..20,24..44 trong measure.json)

Quan sát (số học, không phải định lý):
1. Hyperbolic với mọi d đã đo (2..44), nghiệm đơn. Không cần chuyển sang theo dõi cặp nghiệm phức (cảnh báo của bro chưa kích hoạt). d≤8 là định lý GORZ; d>8 chỉ là số liệu.
2. Hình học nghiệm KHÔNG xấu đi nhanh: δ_d ≈ 0.6/d, trung bình mỗi cặp của D̂ tiến về ≈ −1.3 (chậm). Nghiệm dàn đều, không có cặp nào sắp chập.
3. Nhưng độ nhạy tăng theo hàm mũ: ≈ 10^{0.6 d}; số chữ số cần ≈ 0.65 d (d=44 → 30 chữ số). Hyperbolicity của J_γ^{d,0} chỉ "chịu" được nhiễu hệ số cỡ 10^{-0.65 d}.
Diễn giải: J_γ^{d,0} không gần biên theo nghĩa nghiệm, mà gần biên theo nghĩa HỆ SỐ — bị điều kiện hóa xấu theo cấp mũ (giống hiện tượng Wilkinson). Hệ quả cho 007-D: điều kiện bổ sung (kiểu ii) nào cũng phải điều khiển hệ số với độ chính xác tương đối ~10^{-0.65d}; các bất đẳng thức "thô" trên γ (log-concavity, Turán bậc thấp) gần như chắc không đủ khi d lớn.

Giới hạn:
- Cột "chữ số cần" chứng nhận RELATIVE với giá trị γ trong gamma.json. Muốn thành chứng nhận thật cần bao khoảng Arb cho γ(j) (như đã làm với c_{2m} ở 006-D). 60 chữ số hiện có > 30 cần ⇒ khả thi, chỉ chưa làm.
- Độ nhạy là tuyến tính hóa bậc 1; quy luật 0.6/d, 0.65d là khớp mắt, chưa hồi quy.
