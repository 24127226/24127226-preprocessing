# Tiền xử lý dữ liệu

**Phân tích thống kê, thiết kế pipeline và đánh giá tác động của tiền xử lý dữ liệu**

Đồ án cá nhân môn *Khai thác dữ liệu và Ứng dụng*, Trường ĐH Khoa học Tự nhiên, ĐHQG-HCM.

- **Họ tên:** Phạm Trần Anh Quân
- **MSSV:** 24127226
- **Mã nguồn (GitHub):** <https://github.com/24127226/24127226-preprocessing> (notebook, README, hướng dẫn cài đặt và lịch sử commit)

## Mục tiêu

Dữ liệu thực tế hiếm khi "sạch": có ô bị thiếu, có giá trị bất thường, các cột có đơn vị và thang đo khác nhau. **Tiền xử lý** là bước đưa dữ liệu về dạng phù hợp trước khi xây dựng mô hình.

Cuốn sách áp dụng các kỹ thuật tiền xử lý và dùng **số liệu** để giải thích vì sao chọn từng kỹ thuật. Mỗi kỹ thuật đều được:

1. **Giải thích ý tưởng** bằng lời, kèm công thức.
2. **Cài đặt** bằng Python trên dữ liệu thật.
3. **Đánh giá bằng con số**: kiểm định thống kê, so sánh giữa các phương pháp, và hiệu quả của mô hình trước và sau khi xử lý.

## Dữ liệu sử dụng

| Phần | Loại dữ liệu | Dataset | Quy mô |
|---|---|---|---|
| (a) | Dữ liệu bảng | Rain in Australia (weatherAUS): thời tiết hằng ngày tại 49 trạm ở Úc | 145,460 dòng × 23 cột |
| (b) | Văn bản | IMDB Movie Reviews: bài đánh giá phim | 50,000 bài, 2 nhãn |

## Cấu trúc sách

- **[Thuật ngữ](thuat_ngu.md):** giải thích ngắn gọn các thuật ngữ dùng trong sách.
- **Chương 1, Khám phá dữ liệu bảng:** dữ liệu gồm những gì, phân phối của từng cột, tương quan giữa các cột, nguyên nhân dữ liệu bị thiếu.
- **Chương 2, Tiền xử lý dữ liệu bảng:** điền ô thiếu, xử lý giá trị bất thường, chuẩn hoá, mã hoá, chọn lọc thuộc tính.
- **Chương 3, Khám phá dữ liệu văn bản:** độ dài, từ vựng, định luật Zipf.
- **Chương 4, Tiền xử lý văn bản:** chuẩn hoá, tách từ, đưa từ về dạng gốc, biểu diễn văn bản thành vector.
- **Chương 5, Báo cáo tổng hợp:** so sánh và thảo luận.

## Cách đọc sách

- Mỗi chương mở đầu bằng **câu hỏi cần trả lời**, sau đó đi từ ý tưởng tổng quát đến chi tiết.
- Các thuật ngữ chuyên môn được giải thích ngay lần đầu xuất hiện.
- Số liệu được viết giống kết quả in ra từ code: **dấu chấm** ngăn phần thập phân, **dấu phẩy** ngăn hàng nghìn (ví dụ: 145,460 dòng; p = 0.05).
- Toàn bộ kết quả có thể tái lập bằng cách chạy lại các notebook (hướng dẫn trong [README của repo](https://github.com/24127226/24127226-preprocessing#readme)).
