# PROJECT RIEMANN — Bổ sung hồ sơ, Checkpoint 006 (2026-12-21)

## KẾT LUẬN CHÍNH THỨC 006-C / 006-D (bro chốt, 2026-12-21 00:10 ET)
006-C/006-D KHÔNG tạo ra một tiêu chuẩn RH mới. Nhưng nó đã giúp loại bỏ một hướng có vẻ hứa hẹn bằng cách tìm ra nguyên nhân tổng quát của hiện tượng. Đó là tiến bộ nghiên cứu thực sự — vì giờ ta biết chính xác thứ gì không đáng tiếp tục theo đuổi.

Tóm tắt kỹ thuật (nguồn: exp006C/RESULTS_006-C.md, exp006D/RESULTS_006-D.md):
- c_{2m} = ∫_0^1 y^m dμ(y), μ ≥ 0 (từ Φ > 0), sup supp μ = 1.
- J_c thất bại: Cauchy–Schwarz (mọi dãy moment không suy biến đều log-lồi).
- Q_c hyperbolic khi n ≥ N(d): μ dồn về y = 1 và IS[(1+X)^d] có nghiệm thực đơn (kiểm chính xác d ≤ 40, chọn lọc). Đúng cho mọi độ đo dương kiểu này ⇒ không mang thông tin về zero của Ξ.
- Trạng thái: NHÁNH Q_c ĐÓNG. Không tăng bậc lên 24/50/100.
- Còn treo (không ưu tiên): chứng minh simplicity của IS[(1+X)^d] cho mọi d; chứng nhận "không hyperbolic" cho các ô d=12,n=1.
- Bài học phương pháp: một phép biến đổi chỉ bảo toàn hyperbolicity MỘT chiều thì có thể "tạo ra" hyperbolicity từ cấu trúc chung (moment dương), không từ zero.

## CHECKPOINT 007 — câu hỏi mới (bro đặt)
Có thể xây dựng phép biến đổi T trên đa thức Jensen J_γ^{d,n} của hệ số Taylor γ(n) (GORZ eq.[1]) sao cho
  T(J) hyperbolic ⟺ J hyperbolic ?
Nền: Pólya (1927): RH ⟺ J_γ^{d,n} hyperbolic ∀ d,n; đủ xét n = 0 (đạo hàm bảo toàn hyperbolicity). GORZ 2019: đúng với d ≤ 8 ∀n, và ∀d khi n đủ lớn.

### Bổ đề 007.1 (Bông chứng minh, sơ cấp; gần như chắc chắn là folklore — chưa tra nguồn)
Cho d ≥ 2 và T tuyến tính chéo trên R_d[X]: T(X^k) = λ_k X^k, mọi λ_k ≠ 0. Nếu cả T và T⁻¹ bảo toàn hyperbolicity trên R_d[X] thì λ_k = λ_0 b^k (b thực), tức T chỉ là X ↦ bX nhân hằng số.
Chứng minh. Với 1 ≤ k ≤ d−1:
(a) p = X^{k−1}(X²−1) hyperbolic ⇒ T p = X^{k−1}(λ_{k+1}X² − λ_{k−1}) hyperbolic ⇒ λ_{k−1}λ_{k+1} > 0.
(b) p = X^{k−1}(1+X)² ⇒ T p = X^{k−1}(λ_{k−1} + 2λ_k X + λ_{k+1}X²) hyperbolic ⇒ λ_k² ≥ λ_{k−1}λ_{k+1}.
(c) Áp (b) cho T⁻¹ (hệ số 1/λ_k): 1/λ_k² ≥ 1/(λ_{k−1}λ_{k+1}); do (a) mẫu dương ⇒ λ_k² ≤ λ_{k−1}λ_{k+1}.
Vậy λ_k² = λ_{k−1}λ_{k+1} ∀k ⇒ tỉ số λ_{k+1}/λ_k hằng ⇒ cấp số nhân. □
Hệ quả: mọi phép "nhân hệ số" bảo toàn hai chiều trên TOÀN lớp đa thức đều tầm thường. (Iserles–Saff, nhân k!/(3/2)_k, rõ ràng không phải cấp số nhân ⇒ chỉ một chiều — khớp 006-A/006-D.)
Chưa xử lý: T tuyến tính tổng quát (không chéo). Có tin là biến đổi kiểu Möbius là hết, nhưng CHƯA tra/kiểm nguồn — không được trích như sự thật.

### Hệ quả chiến lược cho 007
Phép biến đổi hữu ích chỉ có thể đến từ:
 (i) tương đương hai chiều CHỈ trên họ cụ thể {J_γ^{d,n}} — phải dùng cấu trúc riêng của γ, không phải của "mọi đa thức";
 (ii) một chiều + điều kiện bổ sung đủ mạnh để khôi phục chiều ngược;
 (iii) phi tuyến.
Cảnh báo (từ Checkpoint 005): tương đương hai chiều trên họ của Ξ thì chỉ là MÃ HÓA LẠI RH; chỉ có giá trị nếu phía bên kia kiểm tra được bằng công cụ độc lập.
Ví dụ có thật của (i): GORZ — J_γ^{d,n} chuẩn hóa → Hermite H_d (tiệm cận, n lớn). Chỗ khó nằm ở n nhỏ, đặc biệt n = 0, d lớn.

### Bước tiếp theo đề xuất
1. Tra tài liệu về "invertible hyperbolicity preservers" / Borcea–Brändén cho T tuyến tính tổng quát.
2. Đo xem J_γ^{d,0} "cách xa" mất hyperbolicity bao nhiêu khi d tăng (khoảng cách nghiệm nhỏ nhất tương đối, biệt thức chuẩn hóa) — để biết điều kiện bổ sung ở (ii) cần mạnh cỡ nào.

## 007 — chia nhánh (bro, 2026-12-21 00:15): 007-A Borcea–Brändén symbol; 007-B phân loại toán tử khả nghịch hai chiều (giả thuyết Möbius/GL2(R)); 007-C đo J_γ^{d,0}; 007-D phép biến đổi riêng cho γ. Nguyên tắc: không tìm T chỉ để biến J_γ thành hyperbolic; chiều ngược phải kiểm độc lập hoặc có điều kiện phụ đủ mạnh; tương đương hai chiều vẫn phải cho tiêu chuẩn dễ kiểm hơn RH.
## 007-C kết quả: exp007C/RESULTS_007-C.md — hyperbolic d=2..44 (số học), nghiệm dàn đều (δ_d≈0.6/d) nhưng cần ≈0.65d chữ số để chứng nhận; độ nhạy ≈10^{0.6d}.
