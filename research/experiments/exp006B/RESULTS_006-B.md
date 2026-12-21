# EXPERIMENT 006-B — kết quả bước 1–3 (Bông, 2026-12-20 ~23:55 ET)

## Bước 1 — Iserles–Saff (đã đọc trực tiếp bản PDF ở link bro gửi)
Iserles & Saff, "Zeros of expansions in orthogonal polynomials", Math. Proc. Camb. Phil. Soc. 105 (1989) 559–572.
- Theorem 2 (tr. 563): nếu hàm sinh G(x,μ)=Σ δ_n P_n(x) μ^n hội tụ và strictly sign consistent với x∈E, μ∈D, và Σ q_k x^k có mọi nghiệm trong D, thì Σ q_k P_k(x)/(δ_k γ_k) có mọi nghiệm trong bao đóng của E (γ_k = chuẩn hóa).
- Proposition 6 (tr. 567, Meixner loại 2 M_k(x;δ,η)): nếu mọi nghiệm của Σ q_k x^k nằm trong (−1/|δ|, 1/|δ|) thì Σ q_k M_k(x;δ,η)/((δ²+1)^k (η)_k) chỉ có nghiệm thực.
- Chuẩn hóa sang f_k của Romik (Bông tự kiểm qua hàm sinh): với δ=0, η=3/2: Σ M_n(x;0,η) μ^n/n! = (1+μ²)^{−η/2} e^{x·arctan μ}, còn Σ f_n(t) z^n = (1+z²)^{−3/4} e^{2t·arctan z}. ⇒ M_n(2t;0,3/2) = n!·f_n(t).
  δ=0 ⇒ khoảng là cả R. Vậy: Σ q_k x^k chỉ có nghiệm thực ⇒ Σ [k!/(3/2)_k] q_k f_k(t) chỉ có nghiệm thực. KHỚP đúng câu Romik trích ("special case of Prop. 6").
- Lưu ý: bản PDF là ảnh quét OCR, ký hiệu bị vỡ; công thức trên Bông dựng lại từ hàm sinh và khớp với trích dẫn của Romik. Một điểm kỹ thuật tự bổ sung: chuỗi hàm sinh chỉ hội tụ |μ|<1, nhưng dạng đóng giải tích thực trên cả R nên đẳng thức moment kéo dài được → khoảng R hợp lệ.
- QUAN TRỌNG: IS là phép chuyển monomial → f_k (nhân λ_k = k!/(3/2)_k ~ (√π/2) k^{−1/2}). Câu 006-A (r^k) là f_k → f_k, khác loại.

## Bước 2 — c_{2n} từ tích phân (3.3) (c2n.py, 60 chữ số)
c_{2n} = 4√2 ∫_1^∞ ω(x)(x+1)^{−3/2}((x−1)/(x+1))^{2n} dx, ω(x)=Σ(2π²k⁴x²−3πk²x)e^{−πk²x}.
c0=0.48099000592798008, c2=0.019418217198542259, c4=0.0020319448877401392, … đến n=40 (c2n.json).
Kiểm chứng: S_40(t)=Σ_{n≤40}(−1)^n c_{2n} f_{2n}(t/2) khớp Ξ(t)=ξ(1/2+it) của mpmath: t=0: 0.497120778188314 (cả hai); t=5: 0.275549997344204 (cả hai); t=20: −3.665544e−5 vs −3.665543e−5.
Tỉ số c_{2n} / (16√2 π^{3/2}√n e^{−4√(πn)}) = 0.488 (n=10), 0.591 (20), 0.683 (40): tiến về 1 rất chậm, phù hợp sai số O(n^{−1/10}) của Định lý 3.2 — chưa phải kiểm chứng giới hạn.

## Bước 3 — tổng riêng S_N có hyperbolic không? (partial.py, 80 chữ số)
| N | bậc | số nghiệm thực | max|Im| | nghiệm dương nhỏ nhất |
| 1 | 2 | 2 | 0 | 7.144 |
| 2 | 4 | 0 | 2.32 | — |
| 5 | 10 | 2 | 6.30 | 16.75 |
| 10 | 20 | 12 | 11.25 | 14.094 |
| 20 | 40 | 24 | 18.67 | 14.134703 |
| 30 | 60 | 40 | 24.56 | 14.134725 |
| 40 | 80 | 56 | 29.62 | 14.134725, 21.022039, 25.010494 |
→ S_N KHÔNG hyperbolic với N≥2 (quan sát số, chưa chứng nhận chính xác). Nghiệm thực ở vùng gần gốc hội tụ về đúng các zero của Ξ (14.1347, 21.0220, 25.0109); nghiệm phức nằm ở xa (|Im| tăng theo N) — hiện tượng cắt cụt điển hình, không phải phản ví dụ cho RH.

## Hệ quả cấu trúc (lập luận, cần soát lại)
Để dùng IS cho Ξ, cần hàm phía monomial g(y)=Σ(−1)^n c_{2n}(3/2)_{2n}/(2n)!·y^n thuộc lớp Laguerre–Pólya. Nhưng (3/2)_{2n}/(2n)! ~ C√n và c_{2n} ~ e^{−4√(πn)} (dưới mũ) ⇒ bán kính hội tụ = 1: g không nguyên ⇒ không thể là LP. Vậy IS KHÔNG áp dụng thẳng cho toàn bộ Ξ. Nếu muốn đi đường IS phải: (a) dùng phép biến đổi khác, hoặc (b) chỉ áp dụng cho đa thức xấp xỉ được dựng khéo hơn cắt cụt.

## Bước 4–5 đề xuất
Thay "tổng riêng" bằng đa thức kiểu Jensen trong cơ sở f_k (tương tự Griffin–Ono–Rolen–Zagier 2019 chứng minh đa thức Jensen của hệ số Taylor của Ξ hyperbolic khi n lớn). Câu hỏi cụ thể: J_{d,n}(t)=Σ_{j≤d} C(d,j)(−1)^j c_{2(n+j)} f_{2j}(t/2) có hyperbolic khi n đủ lớn không? Cần đọc GORZ trước khi chạy.
