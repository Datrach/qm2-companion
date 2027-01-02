# Cơ học lượng tử: từ nguyên lí đến nguyên tử

Tài liệu số đi kèm lần tái bản của cuốn sách *Cơ học lượng tử: từ nguyên lí đến nguyên tử* của Nguyễn Hoàng Hải.
Bản hiện nay là bản dự thảo, tác giả sẽ kiểm tra lại toàn bộ trước khi sách được xuất bản.

## Trong kho có gì

| Thư mục | Nội dung |
|---|---|
| `figures/` | Chương trình Python vẽ các hình trong sách. Tên tệp cho biết chương, ví dụ `ch05_hydrogen.py`. Kiểu chữ và màu chung nằm ở `figure_style.py`. Thư mục con `figures/revised/` có bản mới nhất của những hình được vẽ lại và các hình mới, và được dùng thay cho hàm cùng tên ở thư mục ngoài. Trong đó `latest_edits.py` là bản mới nhất. |
| `figures/ch10_element_data.csv` | Bán kính cộng hoá trị, năng lượng ion hoá, ái lực điện tử, độ âm điện, cấu hình điện tử và nguồn gốc của 118 nguyên tố, kèm nguồn số liệu ở dòng đầu. |
| `checks/check_answers.py` | Tính lại đáp số bằng số của nhiều bài tập, in theo thứ tự chương. |
| `simulation/wave-packet-barrier.html` | Mô phỏng một bó sóng gặp hàng rào thế. Mở bằng trình duyệt, không cần cài đặt. |
| `simulation/cover_orbital_6f.py` | Mô phỏng đã tạo ra hình bìa trước của sách, mỗi chấm là một vị trí của điện tử ở trạng thái 6f của hydrogen. Chọn được trạng thái khác bằng `--n --l --m`. |
| `simulation/cover_double_slit.py` | Vân giao thoa hai khe hiện dần khi số điện tử tăng, như ở bìa sau. |
| `simulation/measurement_cloud.py` | Mô phỏng các phép đo vị trí của điện tử trong nguyên tử hydrogen (hình 5.13), so sánh khoảng cách trung bình đo được với lí thuyết. |
| `simulation/bohm_two_slits.py` | Quỹ đạo của điện tử sau hai khe theo cơ học Bohm (hình 13.2), tính từ phương trình sóng dẫn hướng. Chương trình tự kiểm tra rằng các quỹ đạo không cắt nhau và phân bố trên màn đúng bằng bình phương modulus của hàm sóng. |
| `images/` | Ảnh của các hình do tác giả vẽ. Hình lấy từ nguồn khác không có ở đây. |
| `examples/worked-examples.pdf` | 67 ví dụ có lời giải trong sách. |
| `examples/python/` | Tám chương trình Python ngắn được in trong sách và một chương trình về ma trận của moment động lượng. Tên tệp cho biết chương. |
| `solutions/exercises-and-solutions.pdf` | Toàn bộ 136 bài tập, nguồn của từng bài và lời giải. Số của bài tập, công thức và hình trùng với số trong sách. |
| `ai_tasks/` | Chương trình mẫu cho các khung *Làm việc với AI* của 13 chương, mỗi chương trình in ra các phép tự kiểm tra nêu trong sách. |
| `teaching/teaching-plan.md` | Lộ trình giảng dạy cho học phần 45 tiết và 60 tiết, thứ tự phụ thuộc của các chương và gợi ý đánh giá. |

## Chạy trực tuyến

Không cần cài đặt gì trên máy. Có hai cách.

**Cách 1. Chạy từng chương trình trong trình duyệt.**

1. Mở một tệp trong `examples/python/`, `ai_tasks/`, `simulation/` hoặc `checks/` ở kho này và bấm nút *Copy raw file* ở góc phải phía trên của tệp.
2. Mở [online-python.com/pyodide](https://www.online-python.com/pyodide), xoá nội dung có sẵn trong khung soạn thảo rồi dán chương trình vào.
3. Bấm *Run*. Lần đầu mất khoảng một phút để tải thư viện. Kết quả bằng chữ nằm ở thẻ *Terminal*, hình vẽ nằm ở thẻ *Plots*.
   Các dấu đỏ bên lề và ở thẻ *Problems* chỉ nhắc về cách trình bày mã, ví dụ nhiều lệnh trên một dòng, không phải lỗi. Chương trình chạy đúng khi thẻ *Terminal* ghi `Return Code: 0`.

Hai tệp `ai_tasks/ch09_helium_pyscf.py` và `ai_tasks/ch13_dephasing_qutip.py` cần thư viện PySCF và QuTiP, không có trong trình duyệt. Khi đó hãy dùng `ai_tasks/ch09_helium.py` và `ai_tasks/ch13_dephasing.py`, cho cùng kết quả và chỉ cần NumPy, SciPy.

Các chương trình trong `figures/` dùng chung nhiều tệp nên phải chạy theo cách 2.

**Cách 2. Chạy cả kho trên Google Colab.**
Mở [Google Colab](https://colab.research.google.com), tạo một sổ tay mới, chép các dòng sau vào một ô rồi bấm nút chạy.
Các dòng bắt đầu bằng `!` và `%` là lệnh riêng của Colab, dán vào trang Python khác sẽ báo lỗi.

```
!git clone https://github.com/Datrach/qm2-companion
%cd qm2-companion
!python checks/check_answers.py      # in các đáp số để so sánh với lời giải
!python simulation/cover_orbital_6f.py   # vẽ lại hình bìa, kết quả là tệp orbital_6f_m1.png
!python figures/ch05_hydrogen.py     # vẽ các hình của chương 5 vào thư mục fig/ch1
```

Muốn dùng bản PySCF và QuTiP thì thêm dòng `!pip install pyscf qutip`.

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

## Tác giả

Nguyễn Hoàng Hải: [ORCID 0000-0002-5576-7116](https://orcid.org/0000-0002-5576-7116), [ResearchGate](https://www.researchgate.net/profile/Hai-Nguyen-274)

<!-- Tác giả bổ sung: giấy phép sử dụng mã nguồn, địa chỉ Google Scholar -->
