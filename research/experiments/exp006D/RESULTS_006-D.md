# CHECKPOINT 006-D — Vì sao Iserles–Saff "tạo ra" hyperbolicity cho c_{2n}? (Bông, 2026-12-21 ~00:15 ET)

## Trả lời ngắn
Vì c_{2n} là dãy moment của một độ đo DƯƠNG trên (0,1]. Điều đó (i) buộc Jensen J_c thất bại (Cauchy–Schwarz), và (ii) buộc Q_c hyperbolic khi n đủ lớn (độ đo dồn về điểm trên cùng y=1 + IS áp cho một nghiệm bội). Cả hai đều KHÔNG dùng gì về zero của Ξ ⇒ hyperbolicity của Q_c không mang thông tin về RH.

## 1. Biểu diễn moment (đã kiểm số: tỉ số = 2.0 với m=0,1,5)
Từ hàm sinh Σ f_n(t/2) z^n = (1+z²)^{-3/4} e^{t·arctan z}, đặt z = i·tanh v:
  cos(tv) = sech^{3/2}(v) · Σ_m (−1)^m f_{2m}(t/2) tanh^{2m}(v).
Thay vào Ξ(t)=∫_0^∞ Φ(v)cos(tv)dv ⇒  c_{2m} = 2∫_0^∞ Φ(v) sech^{3/2}(v) tanh^{2m}(v) dv = ∫_0^1 y^m dμ(y),
với y = tanh²v, μ ≥ 0 (vì Φ > 0), sup supp μ = 1.
So sánh: γ(k) của GORZ cũng là moment của Φ, nhưng theo v² (∫Φ v^{2k}) và nhân k!/(2k)!. Shift n ↔ nhân kernel với tanh^{2n}v (không phải đạo hàm của Ξ).

## 2. Vì sao J_c thất bại
J_c^{d,n}(X) = ∫ (1+yX)^d y^n dμ. d=2: biệt thức ∝ a_{n+1}² − a_n a_{n+2} ≤ 0 theo Cauchy–Schwarz (moment luôn log-lồi), dấu = chỉ khi μ là 1 điểm. ⇒ mọi dãy moment không suy biến đều làm Jensen bậc 2 thất bại. Hiện tượng tổng quát, không riêng Ξ.

## 3. Vì sao Q_c hyperbolic khi n lớn — chứng minh
Q_c^{d,n}(t) = ∫ R_d(t; y) y^n dμ(y),  R_d(t;y) = Σ_j C(d,j) λ_j y^j f_j(t) = ảnh IS của (1+yX)^d.
Vì supp μ chạm tới 1: a_{n+j}/a_n → 1 với mỗi j cố định (n→∞). Nên Q_c^{d,n}/a_n → R_d(t;1) theo hệ số; hệ số đầu → C(d,d)λ_d 2^d/d! ≠ 0.
R_d(t;1) = IS[(1+X)^d] hyperbolic (IS Prop. 6). Kiểm CHÍNH XÁC (sympy, Sturm + gcd(R,R')): d = 2,3,4,6,8,12,16,20,24,30,40 đều có d nghiệm thực ĐƠN.
Nghiệm thực đơn bền dưới nhiễu nhỏ ⇒ Định lý (cho các d đã kiểm simplicity): tồn tại N(d) để Q_c^{d,n} hyperbolic ∀ n ≥ N(d). Mệnh đề giữ cho MỌI độ đo dương trên [0,1] có sup supp = 1 (với sup supp = Y<1: giới hạn là R_d(t;Y), cũng hyperbolic, simplicity cần kiểm riêng).
Còn mở: simplicity của R_d(t;1) cho mọi d (chưa chứng minh tổng quát; mới kiểm d≤40 chọn lọc).

## 4. Kiểm chứng tính "chung chung" (cert_generic.py)
Cùng cấu trúc Q trên dãy moment khác (không liên quan Ξ):
- đều a_m=1/(m+1): hyperbolic ở mọi n (d=2,6,12)
- a_m=1/((m+1)(m+2)): hỏng ở n=0 (d=6: 4/6, d=12: 10/12), hyperbolic từ n=1 — y hệt kiểu ngưỡng N(d) của c_{2n}
- 2 nguyên tử 0.5, 0.9: hyperbolic ở mọi n.
⇒ Mẫu "hỏng ở n nhỏ, đúng khi n ≥ N(d)" là tính chất của moment dương, không phải của Ξ.

## 5. 006-D.1 (chứng nhận)
- c_{2m}, m≤22: bao khoảng chặt bằng Arb (python-flint 0.9.0, tích phân có chứng nhận + chặn đuôi giải tích), bán kính tương đối ≤ 3.4e-39 (c2n_certified.py, c2n_balls.json).
- d=12,n=2 và d=16,n=5: CHỨNG NHẬN 12/12 và 16/16 nghiệm thực đơn cho MỌI đa thức trong bao hệ số (đổi dấu xen kẽ đánh giá bằng số học khoảng tại d+1 điểm).
- d=12,n=1 và d=16,n=4: chưa chứng nhận phần "không hyperbolic" (cần Rouché quanh nghiệm phức). Lưu ý d=16,n=4 chưa từng có trong lưới quét 006-C (lưới có n=2 và n=5).

## 6. Kết luận chiến lược
Theo tiêu chí của bro (chỉ tăng bậc lên 24/50/100 khi trả lời được câu 2 hoặc 3): câu 2 và 3 đã có trả lời, nhưng trả lời là "hiện tượng chung của moment dương" ⇒ tăng bậc KHÔNG mang thông tin về RH. Đề xuất đóng nhánh Q_c. Nếu muốn giữ hướng IS thì phải tìm phép biến đổi mà tính hyperbolic của nó TƯƠNG ĐƯƠNG (không chỉ suy ra từ) điều kiện về zero của Ξ — vd. dùng mọi shift n=0 (nơi Q_c thất bại) chứ không phải n lớn.
