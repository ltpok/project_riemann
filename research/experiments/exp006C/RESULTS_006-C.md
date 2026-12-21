# CHECKPOINT 006-C — kết quả (Bông, 2026-12-21 ~00:05 ET)

## 1. Đóng băng chuẩn hóa
- f_k(t)=P_k^(3/4)(t;π/2): f0=1, f1=2t, f2=2t²−3/4, f3=(4t³−6.5t)/3=(4/3)t³−(13/6)t, f4=(2/3)t⁴−(17/6)t²+21/32 (khớp OEIS A344909: hàng 4 = 21,0,−17,0,2 với mẫu số A344910). Hệ số đầu f_k: 2^k/k!.
- Hàm sinh: Σ f_n(t) z^n = (1+z²)^{−3/4} exp(2t·arctan z)  [= (1−iz)^{−3/4+it}(1+iz)^{−3/4−it}].
- Iserles–Saff Prop. 6 với δ=0, η=3/2: M_n(2t;0,3/2)=n!·f_n(t) ⇒ phát biểu: Σq_kX^k hyperbolic ⇒ Σ λ_k q_k f_k(t) hyperbolic, λ_k=k!/(3/2)_k (λ0=1, λ1=2/3, λ2=8/15, λ3=16/35). Biến số: hệ số biến 2 (x_M=2t) không ảnh hưởng tính thực của nghiệm.

## 2. Hai họ đa thức (định nghĩa Bông dùng — bro kiểm lại xem có khớp ý không)
- J_a^{d,n}(X)=Σ_{j≤d} C(d,j) a(n+j) X^j  (GORZ 2019, PNAS, eq. [2]).
- Q_a^{d,n}(t)=Σ_{j≤d} C(d,j) a(n+j) λ_j f_j(t) = ảnh Iserles–Saff của J.
- Hai dãy a: γ(n) của GORZ eq.[1]: (−1+4z²)Λ(1/2+z)=Σγ(n)z^{2n}/n! ⇒ γ(n)=8·n!·b_n với Ξ(t)=Σ(−1)^k b_k t^{2k}; b_k = (2/(2k)!)∫_0^∞Φ(x)x^{2k}dx, Φ(x)=2e^{x/2}ω(e^{2x}). Kiểm: b0=0.4971207781883141=Ξ(0); γ(0)=3.97697, γ(1)=0.0918878, γ(2)=0.00197523.
  Và a(n)=c_{2n} (Romik, từ 006-B).

## 3. Hệ quả logic (đã chứng minh, chỉ ghép 2 định lý đã công bố)
J hyperbolic ⇒ Q hyperbolic (IS Prop.6). Kết hợp GORZ Thm 2 (J_γ^{d,n} hyperbolic ∀n khi d≤8) và Thm 1 (∀d, n đủ lớn):
  → Q_γ^{d,n} hyperbolic với mọi n khi d≤8, và với mọi d khi n đủ lớn.
  → Bước 4 của kế hoạch ("tìm Q_γ không hyperbolic") là VÔ VỌNG với d≤8: một phản ví dụ Q sẽ kéo theo J không hyperbolic, trái với GORZ.
  Hệ quả này dễ, không mới về bản chất; nó chỉ chốt rằng Q_γ không chứa thông tin hơn J_γ.

## 4. Thử nghiệm số (sweep.py, 80 chữ số; d∈{2,3,4,6,8,10,12,16}, n∈{0,1,2,5,10,20})
- a=γ: J và Q đều hyperbolic ở mọi ô đã thử (48/48 mỗi họ), nghiệm đơn (khoảng cách tương đối nhỏ nhất của Q ≈ 0.004 ở d=16). d≤8: khớp định lý; d=10,12,16: chỉ là số liệu.
- a=c_{2n}: J_c KHÔNG hyperbolic ở mọi ô (ví dụ d=2: 0/2 nghiệm thực). Lý do: log c_{2n} ≈ −4√(πn) là hàm lồi ⇒ dãy log-lồi ⇒ biệt thức c(n+1)²−c(n)c(n+2)<0. Tức c_{2n} không phải dãy kiểu Jensen.
- NHƯNG Q_c (có trọng số λ_j) lại hyperbolic ở rất nhiều ô dù J_c thì không ⇒ đây KHÔNG suy ra từ IS, là hiện tượng riêng:
  | d | n nhỏ nhất (trong lưới) mà Q_c hyperbolic | ghi chú |
  | 2–10 | 1 | n=0 thất bại (d=8,10: 2/d thực) |
  | 12 | 2 | n=1: 10/12 thực, max|Im|rel 0.0148 |
  | 16 | 5 | n=1,2: 14/16 thực |
  Mẫu quan sát: Q_c^{d,n} hyperbolic khi n ≥ N(d), N(d) tăng theo d — giống dạng GORZ Thm 1. CHƯA chứng minh, chưa chứng nhận chính xác.

## 5. Bước tiếp theo
(a) Chứng nhận chính xác (Sturm trên xấp xỉ hữu tỉ có cận sai số) vài ô Q_c, đặc biệt các ô biên d=12,n=1/2 và d=16,n=2/5.
(b) Tìm N(d) chính xác cho d đến ~24 (cần c_{2n} tới ~60).
(c) Thử chứng minh kiểu GORZ Thm 8: tìm khai triển tiệm cận của c_{2(n+j)}/c_{2n} (Romik Thm 3.2 chỉ cho sai số O(n^{−1/10}), cần mạnh hơn) và chứng minh Q_c (chuẩn hóa) → một đa thức giới hạn có nghiệm thực đơn.
(d) Câu hỏi thật: Q_c liên hệ gì tới zero của Ξ? Hiện chưa có đường nối — phải chỉ ra được trước khi đầu tư sâu.
