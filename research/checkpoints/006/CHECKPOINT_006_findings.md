# Checkpoint 006 — kết quả bước đầu (Bông, 2026-12-20)

## 1. Nguồn gốc (đã đọc trực tiếp)
Dan Romik, "Orthogonal polynomial expansions for the Riemann xi function", arXiv:1902.06330 (v3, 86 trang); bản tạp chí: Acta Arithmetica 200 (2021), 259–329, DOI 10.4064/aa200515-10-3.

Chương 7, Final remarks, mục (3), tóm ý (không chép nguyên văn): Poisson flow của họ f_n không bảo toàn hyperbolicity theo thời gian liên tục (Mục 3.5), nhưng có thể vẫn còn một dạng bảo toàn yếu hơn ở các giá trị rời rạc. Câu hỏi:
> Có tồn tại hằng số 0 < r0 < 1 sao cho: NẾU Σ a_k r0^k f_k(t) chỉ có nghiệm thực THÌ Σ a_k f_k(t) cũng chỉ có nghiệm thực?
Romik gợi ý dùng kỹ thuật biorthogonal của Iserles và cộng sự (tài liệu [37]–[40] trong bài).

=> CHIỀU KÉO THEO: P_{r0} hyperbolic ⇒ P hyperbolic. Tương đương: phép T: b_k ↦ r0^(-k) b_k (phóng to hệ số bậc cao) phải bảo toàn tính chỉ-có-nghiệm-thực.

Mệnh đề 3.9 (đã đọc): P(t)=(t−2)(t−2.01)(t−4) viết theo f_k(t/2); τ1=0.1, τ2=−0.05; hai đa thức Poisson-flow đều có nghiệm không thực. Chỉ là phản ví dụ cho dòng liên tục tại 2 giá trị τ cụ thể; KHÔNG loại trừ r0 rời rạc.

## 2. Định nghĩa f_n dùng để tính
f_n(x) = P_n^(3/4)(x; π/2). Hồi quy (OEIS A344909): f_0=1, f_1=2x, f_n = (2x f_{n−1} − (n−1/2) f_{n−2})/n. Lưu ý Romik dùng biến t (chưa chia 2) trong câu hỏi (3).

## 3. Kết quả bước đầu
- Bậc 2: ĐÚNG với mọi r0 ∈ (0,1) (chứng minh tay): Q=b0+b1 f1+b2 f2 = 2b2 x²+2b1 x+(b0−3b2/4), thực-nghiệm ⇔ b1² ≥ 2b0b2 − 1.5 b2². Phóng to (b1/r0, b2/r0²): điều kiện thành b1² ≥ 2b0b2 − 1.5 b2²/r0², yếu hơn ⇒ luôn giữ.
- Thử ngẫu nhiên (số thực dấu phẩy động, 40.000 mẫu/ô, nghiệm của Q ~ N(0,3)):
  | bậc | r0=0.1 | r0=0.5 | r0=0.9 |
  | 3 | 0 lỗi | 381 | 1128 |
  | 4 | 0 | 681 | 2484 |
  | 5 | 0 | 509 | 3887 |
  Ví dụ (bậc 3, r0=0.5): Q có nghiệm ≈ 4.028, 3.755, 4.435 → P có cặp nghiệm ≈ 1.363 ± 0.337i (phần ảo lớn, không phải nhiễu số).
- Bậc 6, r0=0.1, 8.000 mẫu (mpmath): 0 lỗi. Bậc 7–8 chưa chạy xong.

## 4. Diễn giải (CHƯA phải chứng minh)
- r0 = 0.5 và 0.9 gần như chắc chắn bị loại (cần xác minh lại 1 ví dụ bằng số học chính xác / Sturm).
- Trực giác vì sao r0 nhỏ có vẻ được: khi r0→0, hệ số bậc cao nhất áp đảo nên P → bội của f_n, mà f_n (đa thức trực giao) có n nghiệm thực đơn ⇒ với MỖI bậc n cố định chắc có r0(n) đủ nhỏ.
- Câu hỏi thật sự trở thành: inf_n r0(n) > 0 hay → 0? Nếu r0(n)→0 khi n→∞ thì câu trả lời cho Romik là KHÔNG.
- Ngay cả nếu có r0, còn phải chuyển sang chuỗi vô hạn của Ξ và đúng chiều (Nhiệm vụ 5).

## 5. Việc tiếp theo
1. Xác minh chính xác phản ví dụ r0=0.5 (Fraction + Sturm).
2. Với mỗi n=3..10, tìm r0*(n) = sup các r0 bảo toàn (tối ưu hóa trên nghiệm của Q, ưu tiên các cụm nghiệm sát nhau/nghiệm kép) → vẽ r0*(n) theo n.
3. Đọc Iserles–Saff (Prop. 6) về k!/(3/2)_k a_k f_k: so sánh với phép co r0^k.

## UPDATE 2026-12-20 23:30 — 006-A done
Romik (3) answered NO for every r0 via (t−c)³, exact discriminant; see exp006A/RESULTS_006-A.md. Prior claim exists on rStation (2026-11-02, sextic). Earlier "r0=0.1 looks fine" was a random-sampling artifact — worst cases are clustered roots far out (c≈4.7/r).

## UPDATE — 006-B bước 1–3: xem exp006B/RESULTS_006-B.md (IS Prop.6 verified+normalized; c_{2n} to n=40 verified vs Ξ; partial sums not hyperbolic; IS can't apply directly to Ξ since monomial-side series has radius 1).

## UPDATE — 006-C: exp006C/RESULTS_006-C.md. Q_γ hyperbolic for d≤8 follows from IS+GORZ (no new info). J_c fails (c_{2n} log-convex) but IS-weighted Q_c is hyperbolic for n≥N(d) in tests — unexplained, unproved.

## UPDATE — 006-D: exp006D/RESULTS_006-D.md. c_{2m}=∫y^m dμ (μ≥0 on (0,1], from Φ>0). J_c fails by Cauchy–Schwarz; Q_c hyperbolic for n≥N(d) because μ concentrates at y=1 and IS[(1+X)^d] has simple real roots (exact d≤40). Generic for positive moments ⇒ no RH info. Recommend closing Q_c branch.

## CLOSED (bro, 2026-12-21): 006-C/006-D give no new RH criterion; Q_c branch closed. Formal conclusion + Checkpoint 007 question + Lemma 007.1 in DOSSIER_ADDENDUM_006.md.
