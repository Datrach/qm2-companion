# Cơ học lượng tử: từ nguyên lí đến nguyên tử

Tài liệu số đi kèm lần tái bản của cuốn sách *Cơ học lượng tử: từ nguyên lí đến nguyên tử* của Nguyễn Hoàng Hải.
Bản hiện nay là bản dự thảo, tác giả sẽ kiểm tra lại toàn bộ trước khi sách được xuất bản.

## Trong kho có gì

| Thư mục | Nội dung |
|---|---|
| `figures/` | Chương trình Python vẽ các hình trong sách. Tên tệp cho biết chương, ví dụ `ch05_hydrogen.py`. Kiểu chữ và màu chung nằm ở `figure_style.py`. |
| `figures/ch10_element_data.csv` | Bán kính cộng hoá trị, năng lượng ion hoá, ái lực điện tử, độ âm điện, cấu hình điện tử và nguồn gốc của 118 nguyên tố, kèm nguồn số liệu ở dòng đầu. |
| `checks/check_answers.py` | Tính lại đáp số bằng số của nhiều bài tập, in theo thứ tự chương. |
| `simulation/wave-packet-barrier.html` | Mô phỏng một bó sóng gặp hàng rào thế. Mở bằng trình duyệt, không cần cài đặt. |
| `images/` | Ảnh của các hình do tác giả vẽ. Hình lấy từ nguồn khác không có ở đây. |
| `examples/worked-examples.pdf` | 59 ví dụ có lời giải trong sách. |
| `examples/python/` | Tám chương trình Python ngắn được in trong sách và một chương trình về ma trận của moment động lượng. Tên tệp cho biết chương. |
| `solutions/exercises-and-solutions.pdf` | Toàn bộ 129 bài tập và lời giải. Số của bài tập, công thức và hình trùng với số trong sách. |
| `teaching/teaching-plan.md` | Lộ trình giảng dạy cho học phần 45 tiết và 60 tiết, thứ tự phụ thuộc của các chương và gợi ý đánh giá. |

## Cài đặt và chạy

Cần Python 3.10 trở lên.

```bash
python -m pip install -r requirements.txt
python checks/check_answers.py      # in các đáp số để so sánh với lời giải
python examples/python/ch04_wave_packet_barrier.py   # một chương trình in trong sách
python figures/ch05_hydrogen.py    # vẽ lại các hình của chương 5
```

Hình được ghi vào thư mục `fig/ch1/` của kho, dưới dạng PDF.
Nếu máy không có phông TeX Gyre Pagella, chương trình vẫn chạy và dùng phông mặc định của matplotlib.

## Tự kiểm tra một kết quả

1. Đọc câu hỏi vật lí và ước lượng bậc độ lớn của đáp số.
2. Tự lập phương trình và nêu rõ các gần đúng.
3. Tính bằng tay, bằng Python hoặc nhờ AI.
4. Kiểm tra thứ nguyên và một trường hợp giới hạn đã biết.
5. So sánh với kết quả của `check_answers.py`, với lời giải và với số liệu thực nghiệm.

Số liệu thực nghiệm: [NIST Atomic Spectra Database](https://www.nist.gov/pml/atomic-spectra-database), [CODATA 2022](https://physics.nist.gov/cuu/Constants/index.html).

Khi thấy kết quả khác với sách, hãy mở một mục trong thẻ *Issues* của kho, ghi số bài tập, cách tính và kết quả.

## Trích dẫn

Nguyễn Hoàng Hải, *Cơ học lượng tử: từ nguyên lí đến nguyên tử*, NXB Đại học Quốc gia Hà Nội.

Các câu lệnh Matlab của lần xuất bản thứ nhất (2022): <http://dx.doi.org/10.13140/RG.2.2.26614.57924>

## Tác giả

Nguyễn Hoàng Hải: [ORCID 0000-0002-5576-7116](https://orcid.org/0000-0002-5576-7116), [ResearchGate](https://www.researchgate.net/profile/Hai-Nguyen-274)

<!-- Tác giả bổ sung: giấy phép sử dụng mã nguồn, địa chỉ Google Scholar -->
