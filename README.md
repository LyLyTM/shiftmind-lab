# shiftmind-lab

Kiểm chứng số học chính xác (Fraction) các con số trong abstract về
**ShiftMind — dual-system reinforcement learning cho suy luận cấu trúc
phân tử từ phổ NMR** (arXiv:2612.44685, Jiarun Liu + 30 tác giả, nộp
28/12/2026). Chỉ đọc abstract chính thức; repo này **không** tái lập
ShiftMind, specialist System 1 hay dual-system RL gốc. Mọi mô hình đồ
chơi đều ghi rõ là đồ chơi.

## Bối cảnh từ abstract

- Specialist đóng băng (System 1) đề xuất ứng viên; mô hình ngôn ngữ
  suy luận (System 2) kiểm chứng và sửa bằng tri thức hóa học từ
  pretraining. Dual reward thưởng nhận diện đúng, cộng bonus khi khôi
  phục được đáp án lúc mọi lần gọi System 1 đều xếp phân tử khác lên
  đầu.
- Từ **400.613 hồ sơ phân tử** dựng **23.808 cặp câu hỏi song ngữ**,
  nhóm theo bằng chứng sẵn có thành curriculum cho mixed RL; alignment
  RL dạy agent xin thêm bằng chứng còn thiếu và giải thích xếp hạng.
- **ShiftMind-176B**: looped Transformer + recursive self-improvement
  lúc inference, xây trên Flash Next với **6B tham số backbone active
  mỗi token**. Top-1 **91,41%** trên Spectune-524, **90,20%** trên
  FairNMR-500 có công thức (**90,82% overall**). Trên Spectune-524,
  Top-1 vượt coverage top-20 của specialist **4,01 điểm phần trăm**.

Abstract không nêu: Top-1 của specialist, số lần gọi System 1 mỗi bài
và hợp của các danh sách ứng viên, độ chính xác không công thức trên
FairNMR, số vòng lặp/token/latency/chi phí inference, cỡ specialist,
số nhóm curriculum, baseline agent trước RL, seed/phương sai.

## Phát hiện

- **Khôi phục duy nhất số nguyên:** 91,41% của 524 chỉ khớp **479/524**
  (sai 45); 90,20% của 500 là đúng **451/500** (sai 49). Gộp hai
  benchmark: **930/1.024 = 90,8203125%**, khớp đúng "90,82% overall" —
  trong khi trung bình đơn giản hai phần trăm là 90,805% (làm tròn
  90,81). Vậy "overall" là số gộp theo mẫu số, không phải trung bình
  hai benchmark; abstract đặt nó trong ngoặc sau FairNMR nên dễ đọc
  nhầm thành số riêng của FairNMR.
- **Chênh top-20 là đúng 21 phân tử:** +4,01 điểm trên 524 bài chỉ
  khớp 21/524 = 4,0076 điểm, nên coverage top-20 của specialist là
  **458/524 ≈ 87,40%**, specialist trượt top-20 đúng 66 bài. Vì Top-1
  của specialist không vượt coverage top-20 của chính nó, agent hơn
  Top-1 specialist **ít nhất** 4,01 điểm — biên thật có thể lớn hơn
  nhiều, abstract không cho.
- **Ít nhất 21 đáp án đúng nằm ngoài top-20 của specialist:** giao của
  tập agent-đúng (479) với tập trong-top-20 (458) bị chặn Fréchet
  trong [413 ; 458], nên số agent đúng ngoài top-20 nằm trong
  **[21 ; 66]** — tức khôi phục **ít nhất 7/22 ≈ 31,82%** số bài
  specialist trượt top-20, và ít nhất 21/479 ≈ 4,38% số đáp án đúng
  của agent đến từ ngoài danh sách 20 ứng viên đầu. Đây là bằng chứng
  định lượng cho luận điểm "recover overlooked structures", nhưng
  trần 66 cho thấy tỉ lệ khôi phục thật không xác định từ abstract.
  Lưu ý: nếu agent gọi System 1 nhiều lần, hợp các danh sách có thể
  rộng hơn một top-20 duy nhất; số lần gọi không nêu.
- **Hai benchmark không tách được bằng thống kê đồ chơi:** Wilson 95%
  (iid đồ chơi) Spectune [88,70 ; 93,52]%, FairNMR [87,28 ; 92,51]%,
  gộp [88,90 ; 92,44]% — chồng nhau rộng; chênh 1,21 điểm giữa hai
  benchmark nằm trong nhiễu mẫu cỡ ~500. Điều kiện "có công thức" của
  FairNMR cũng không có số đối chứng không công thức trong abstract.
- **Tỉ lệ dữ liệu 23.808/400.613 ≈ 5,94% cặp trên hồ sơ** (16,83 hồ
  sơ/cặp; song ngữ hàm ý 47.616 câu hỏi nếu mỗi cặp là hai ngôn ngữ).
  Đây không phải tỉ lệ sử dụng: abstract không nói hồ sơ bị lọc, tái
  dùng hay mỗi cặp cần mấy hồ sơ, nên độ phủ dữ liệu không suy ra được.
- **6B active trên 176B tổng = 3/88 ≈ 3,41%** (tổng gấp 29,33 lần
  active). Nhưng looped Transformer + recursive self-improvement nghĩa
  là chi phí inference nhân theo số vòng lặp và số token — đồ chơi
  2/4/8 vòng cho 12/24/48B lượt tham số-active mỗi token. Abstract
  không cho số vòng, token, latency hay chi phí, và không rõ 176B có
  gồm specialist hay không, nên độ chính xác chưa chuẩn hóa theo
  compute và không so chi phí được với specialist.

## Chạy

```bash
python3 -m unittest discover tests
python3 benchmarks/run_benchmarks.py
```

Thư viện chuẩn thuần, không phụ thuộc ngoài.

## English summary

Exact-arithmetic (Fraction) audit of the ShiftMind abstract
(arXiv:2612.44685): 91.41% on Spectune-524 uniquely recovers 479/524
and 90.20% on FairNMR-500 is 451/500, pooling to 930/1024 =
90.8203125% — matching the reported 90.82% overall, unlike the simple
average 90.805%. The +4.01-point gap over the specialist's top-20
coverage is exactly 21 items (458/524), so at least 21 agent-correct
answers lie outside the specialist top-20 (Frechet bounds [21, 66]),
recovering at least 7/22 ≈ 31.82% of specialist top-20 misses. Toy
Wilson intervals for the two benchmarks overlap widely; 23,808 QA
pairs from 400,613 records is a 5.94% pair-per-record ratio with
unknown reuse; 6B active of 176B total is 3/88 ≈ 3.41%, but loop
count, tokens, and latency are unreported so accuracy is not
compute-normalised. Abstract-only; no reimplementation.
