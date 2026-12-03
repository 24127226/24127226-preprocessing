# Chương 5: Báo cáo tổng hợp

Chương này đặt kết quả của bốn chương trước cạnh nhau. Mục 1 tóm tắt các lựa chọn và tác động đo được ở từng phần dữ liệu. Mục 2 so sánh hai phần với nhau, để tìm những điều đúng với cả dữ liệu bảng lẫn văn bản. Mục 3 thảo luận những giới hạn của đồ án, và mục 4 đối chiếu nội dung với tiêu chí chấm điểm.

## 1. Tóm tắt kết quả

### 1.1. Phần (a): dữ liệu bảng, Rain in Australia

Bài toán: từ số liệu thời tiết của một ngày tại một trạm, dự đoán có mưa trên 1 mm trong 24 giờ kể từ 9 giờ sáng hôm đó hay không (Chương 1, mục 1.4 và 3.6).

**Những gì Chương 1 phát hiện**

| Phát hiện | Bằng chứng | Hệ quả cho Chương 2 |
|---|---|---|
| Không cột số nào có phân phối chuẩn theo kiểm định, nhưng mức lệch rất khác nhau | Cả 16 cột bị bác bỏ ở D'Agostino-Pearson; với mẫu 500 giá trị lặp 200 lần, tỉ lệ bác bỏ từ 17.5% (áp suất) đến 100% (lượng mưa) | Chọn cách chuẩn hoá theo kiểu lệch của từng nhóm cột |
| Ba cặp cột trùng thông tin | Hệ số tương quan 0.985, 0.961 và 0.902 | Đo VIF, thử tạo cột mới |
| Dữ liệu không thiếu ngẫu nhiên | Little's MCAR test tự cài đặt: $d^2$ gấp 9.26 lần số bậc tự do; vẫn bác bỏ ở 30/30 mẫu nhỏ | Điền bằng phương pháp dựa trên các cột khác |
| Thiếu theo trạm đo (MAR) | Cramér's V theo trạm tới 0.91; 19/49 trạm chưa từng đo số giờ nắng | Kiểm tra thêm kiểu "thiếu cả trạm" |
| Hướng gió thiếu vì trời lặng gió | 82.8% số ô thiếu của hướng gió buổi sáng rơi vào ngày lặng gió | Gán nhóm `Calm` thay vì điền |
| Nhãn mất cân bằng | 75.84% ngày không mưa, 21.91% ngày mưa | Chia phân tầng, đọc F1 cùng ROC-AUC và PR-AUC |

**Những gì Chương 2 chọn, và bằng chứng**

| Bước | Lựa chọn | Bằng chứng chính |
|---|---|---|
| Điền ô thiếu | MICE có giới hạn | NRMSE 0.517, so với 0.989 khi điền bằng trung bình; vẫn tốt nhất khi che cả một trạm |
| Ngoại lai | Không loại bỏ | Dòng bị đánh dấu có tỉ lệ ngày sắp mưa cao gấp 2 đến 3 lần mức chung; loại bằng IQR làm PR-AUC giảm từ 0.690 xuống 0.607 |
| Chuẩn hoá | Mỗi nhóm cột một cách, theo Chương 1 | Tốt nhất với Logistic Regression, thắng Z-score ở 5/5 phần kiểm định chéo |
| Đa cộng tuyến | 14 cột số, có 3 cột mới | VIF lớn nhất giảm từ 56.1 xuống 5.6, điểm số giữ nguyên |
| Mã hoá | Vòng tròn cho hướng gió, One-Hot cho trạm | Gọn nhất (57 cột) trong ngưỡng một sai số chuẩn; VIF lớn nhất 2.68 |
| Chọn đặc trưng | 60 đặc trưng | Ít nhất trong ngưỡng một sai số chuẩn (0.6093), kiểm tra trên toàn bộ tập train |
| Mất cân bằng | Trọng số lớp | Đơn giản nhất trong ngưỡng (0.6305); Recall tăng từ 0.52 lên 0.78 |

**Tác động đo trên tập test.** Pipeline cuối đạt F1 0.6342, ROC-AUC 0.8760, PR-AUC 0.7126. Khoảng tin cậy bootstrap (Chương 2, mục 8.2) tách được hai loại tác động:

- Riêng các bước tiền xử lý (75 đặc trưng, chưa xử lý mất cân bằng, so với tiền xử lý tối giản) làm mô hình tốt hơn một cách có thật nhưng nhỏ: F1 tăng 0.0067 (khoảng tin cậy 95% từ +0.0010 đến +0.0121), ROC-AUC tăng 0.0024 (từ +0.0010 đến +0.0038), PR-AUC tăng 0.0060 (từ +0.0031 đến +0.0089).
- Trọng số lớp làm F1 tăng nhiều hơn hẳn (+0.0252), nhưng PR-AUC giảm 0.0035. Đây là một sự đánh đổi Precision lấy Recall.
- So với cách làm tối giản có cùng trọng số lớp, chênh lệch F1 và ROC-AUC của pipeline cuối nằm trong khoảng dao động ngẫu nhiên; chỉ PR-AUC hơn rõ (+0.0047, khoảng tin cậy từ +0.0011 đến +0.0081).

### 1.2. Phần (b): dữ liệu văn bản, IMDB

Bài toán: từ nội dung một bài review phim, đoán người viết khen hay chê.

**Những gì Chương 3 phát hiện**

| Phát hiện | Bằng chứng | Hệ quả cho Chương 4 |
|---|---|---|
| Có review trùng, kể cả giữa tập train và tập test | 123 review của tập test trùng nguyên văn với tập train | Bỏ các bản trùng |
| Độ dài không phân biệt hai lớp | Mann-Whitney U: p = 0.65, CL = 0.498 | Theo dõi độ dài khi làm sạch, không cần giữ nó như một tín hiệu |
| Văn bản thô còn thẻ HTML | "br" đứng trong top-10 từ; thẻ `<br />` có ở 58.66% số review | Bắt buộc có bước loại bỏ HTML |
| Từ phủ định nghiêng về lớp negative và nằm trong danh sách stop words | Ví dụ "no" có log-ratio −0.60 | Đo tác động của việc loại stop words |
| Điểm chấm x/10 trong bài gần như quyết định nhãn | Điểm từ 4 trở xuống: 99.2% là negative; từ 7 trở lên: 96.5% là positive | Giữ điểm chấm khi xoá số |
| Định luật Zipf khớp ở đầu bảng, đuôi rất dài | $s$ = 1.04 trên 1,000 từ đầu ($R^2$ = 0.997); 38.3% số type chỉ xuất hiện một lần | Đo tỉ lệ OOV, bỏ từ quá hiếm khi biểu diễn |

**Những gì Chương 4 chọn, và bằng chứng**

| Bước | Lựa chọn | Bằng chứng chính |
|---|---|---|
| Pipeline làm sạch | 5 bước, giữ điểm x/10 và dấu nháy trong từ | Số type giảm từ 280,617 xuống 80,187 mà độ dài gần như không đổi |
| Tokenization | Tách theo từ cho các mô hình đếm từ | OOV trên tập test: word-level 1.37%, sentence-level 97.22%, BPE 0.0004% |
| Stop words | Giữ nguyên | Accuracy kiểm định chéo: bỏ stop words giúp Naive Bayes trên từ đơn (từ 0.8458 lên 0.8619), nhưng không giúp TF-IDF có cụm hai từ (0.8905 khi bỏ, 0.8913 khi giữ) |
| Dạng gốc | Không dùng | Accuracy kiểm định chéo: Porter 0.8865, Snowball 0.8868, WordNet 0.8881, đều không hơn 0.8889 khi không đưa về dạng gốc |
| Biểu diễn | TF-IDF với n = 1 đến 2 | Accuracy test 0.8917, so với 0.8691 của Bag of Words và 0.8546 của Word2Vec |
| Biểu diễn ngữ nghĩa | Sentence Transformer chưa thay được TF-IDF cho bài toán này | Linear SVM đạt 0.791 so với 0.862 của TF-IDF trên cùng 2,000 review |

## 2. So sánh và thảo luận

### 2.1. Thông tin có ích thường trông giống "rác"

Ở cả hai phần dữ liệu, những thứ trông bất thường lại mang tín hiệu mạnh:

- Với dữ liệu thời tiết, những dòng bị coi là ngoại lai có tỉ lệ ngày sắp mưa cao gấp 2 đến 3 lần mức chung. Xoá chúng làm mô hình kém đi.
- Với văn bản, các con số trông như ký tự thừa, nhưng điểm chấm "1/10" hay "8/10" gần như quyết định nhãn. Quy tắc "xoá mọi con số" sẽ xoá mất tín hiệu đó.

Cả hai lần, ta chỉ thấy điều này nhờ kiểm tra dữ liệu **trước khi** viết quy tắc làm sạch. Văn bản IMDB còn có hai cái bẫy cho quy tắc viết theo thói quen: quy tắc bắt hashtag sẽ bắt nhầm số thứ tự "#1", và quy tắc bắt URL viết lỏng sẽ bắt nhầm tiếng kêu "Awww." (Chương 3, mục 6).

### 2.2. Tiền xử lý tốt hay xấu tuỳ vào mô hình đi sau

- Với dữ liệu bảng, chuẩn hoá theo nhóm cột tốt nhất cho Logistic Regression, nhưng với kNN thì Z-score cho mọi cột cho F1 và ROC-AUC cao nhất (Chương 2, mục 3.4). Mức thay đổi áp suất có quan hệ hình chữ U với mưa, nên mô hình cây tận dụng được còn mô hình tuyến tính thì khó (Chương 2, mục 4.3 và 6.3).
- Với văn bản, bỏ stop words giúp Naive Bayes trên từ đơn nhưng không giúp TF-IDF có cụm từ; giữ lại từ phủ định là có ích khi mô hình đọc được cụm "not good" (Chương 4, mục 3).

Vì vậy, với câu hỏi của đề bài "loại bỏ stop words có luôn cải thiện kết quả không", câu trả lời là không. Ví dụ về chuẩn hoá ở dữ liệu bảng cho thấy điều tương tự: một bước tiền xử lý chỉ nên được chọn sau khi đo trên đúng mô hình sẽ dùng.

### 2.3. Đo đúng thứ cần đo

- **F1 phụ thuộc ngưỡng.** Ở dữ liệu thời tiết, xoá ngoại lai bằng IQR làm F1 tăng từ 0.594 lên 0.609, nhưng ROC-AUC và PR-AUC đều giảm (Chương 2, mục 2.5). Trọng số lớp làm F1 tăng nhưng PR-AUC giảm (mục 8.2). Hai chỉ số không phụ thuộc ngưỡng cho biết mô hình có thật sự phân biệt hai lớp tốt hơn không.
- **Kiểm định trên dữ liệu lớn rất nhạy.** Với hơn 75,000 giá trị mỗi cột, cả 16 cột thời tiết đều "không chuẩn", nên mức lệch được đo thêm bằng skewness, kurtosis và các mẫu nhỏ 500 giá trị (Chương 1, mục 2.4 và 2.5). Với văn bản, độ lớn khác biệt CL của TTR chỉ là 0.471 dù p-value rất nhỏ (Chương 3, mục 4).
- **Chênh lệch nhỏ cần đi kèm độ bất định.** Quy tắc một sai số chuẩn dùng độ dao động giữa các phần kiểm định chéo; khoảng tin cậy bootstrap dùng độ dao động của tập test.

### 2.4. Đo mức tách lớp không dùng nhãn khác với hiệu quả của mô hình

- Ở dữ liệu thời tiết, hình chiếu PCA, t-SNE và UMAP đều cho thấy hai lớp chồng lấn nhiều; hai cụm lớn trên hình là ngày có mưa và ngày không mưa **hôm nay**, chưa phải ngày mai.
- Ở văn bản, silhouette theo nhãn thật chỉ từ 0.0010 đến 0.0546, vậy mà Logistic Regression vẫn đoán đúng gần 89%: thông tin về cảm xúc chỉ nằm ở một phần nhỏ các chiều, và mô hình có học biết dồn trọng số vào đó.
- Sentence Transformer chia review theo **chủ đề** phim (ARI với nhãn chỉ 0.0080). Một biểu diễn mang nhiều thông tin về nghĩa chưa chắc mang đúng loại thông tin mà bài toán cần.

### 2.5. Chống rò rỉ dữ liệu

Hai thí nghiệm cố tình làm sai cho thấy mức độ nguy hiểm của rò rỉ:

| Thí nghiệm | Con số đánh giá khi làm sai | Con số thật |
|---|---|---|
| Target Encoding không cross-fitting trên một cột ngẫu nhiên (Chương 2, mục 5.4) | ROC-AUC 0.806 trên phần học | 0.499 trên dữ liệu mới, tức đoán mò |
| SMOTE trước khi kiểm định chéo (Chương 2, mục 7.2) | F1 kiểm định chéo 0.7936 | F1 trên tập test 0.6346 |

Ở văn bản, 123 review trùng giữa tập train và tập test là một dạng rò rỉ khác, và đã được loại bỏ (Chương 3, mục 1.2).

### 2.6. Những phần tự cài đặt

Đề bài giới hạn danh sách thư viện, nên các phương pháp sau được tự cài đặt bằng các thư viện được phép:

| Phương pháp | Chương | Kiểm chứng |
|---|---|---|
| Little's MCAR test, kèm thuật toán EM | 1, mục 4.5 và 4.6 | Kết luận đứng vững ở 30/30 mẫu nhỏ và sau khi đổi sang điểm theo thứ hạng |
| Binary Encoding, mã hoá vòng tròn cho hướng gió | 2, mục 5.1 | So sánh với các cách mã hoá khác bằng cùng thước đo: F1 kiểm định chéo, VIF, số thành phần PCA |
| UMAP | 2, mục 6.5 | Trustworthiness 0.9415, đứng giữa t-SNE (0.9789) và PCA (0.9011) |
| Word cloud | 3, mục 3.4 | Vẽ bằng matplotlib |
| Word2Vec (skip-gram với negative sampling) | 4, mục 5.2 | Các từ gần "boring" là "predictable", "tedious", "dull" |

Việc tự cài UMAP còn làm lộ ra một tác dụng phụ của bước điền ô thiếu: 5.0% số ô bốc hơi được MICE điền bị cắt về đúng 0, trong khi chỉ 0.29% số ô đo thật bằng 0. Những ngày đó tạo thành các cụm nhỏ tách riêng trên hình UMAP (Chương 2, mục 6.5).

## 3. Giới hạn và hướng mở rộng

| Giới hạn | Ảnh hưởng | Hướng mở rộng |
|---|---|---|
| Dữ liệu thời tiết được chia ngẫu nhiên, không theo thời gian | Kết quả có thể lạc quan hơn dự báo thật | Học trên các năm đầu, kiểm tra trên các năm sau |
| Nhãn và số liệu buổi chiều có khoảng thời gian chồng lên nhau | Đây là bài toán dự báo ngắn hạn | Thử chỉ dùng số liệu đo trước 9 giờ sáng |
| Mọi so sánh ở Chương 2 dùng Logistic Regression | Kết luận có thể khác với mô hình cây | Lặp lại các so sánh chính với Gradient Boosting |
| Chỉ dùng số liệu của một ngày tại một trạm | Hình chiếu ở Chương 2 (mục 6.5) cho thấy hai lớp chồng lấn nhiều; biến đổi các cột hiện có khó tạo khác biệt lớn | Thêm đặc trưng của những ngày trước, cho cả MICE lẫn mô hình |
| Ngưỡng quyết định cố định ở 0.5 | Chưa thử cách đổi Precision lấy Recall bằng ngưỡng | Chọn ngưỡng bằng kiểm định chéo, so với trọng số lớp |
| Sentence Transformer chỉ đọc 256 token đầu; 38.6% review của mẫu bị cắt | Có thể đánh giá thấp mô hình | Cắt review thành từng câu rồi lấy trung bình |
| Nhiều thí nghiệm dùng mẫu con để tiết kiệm thời gian | Kết quả dao động nhẹ | Chương 2 đã lặp lại các thí nghiệm quan trọng hoặc kiểm tra lại trên toàn bộ tập train; Chương 4 mới dừng ở sai số chuẩn, chưa có khoảng tin cậy bootstrap |

## 4. Đối chiếu với tiêu chí chấm điểm

| Tiêu chí | Nội dung trong sách |
|---|---|
| EDA thống kê với kiểm định phân phối và MCAR test | Chương 1, phần 2 (kiểm định phân phối) và phần 4 (Little's MCAR test, cơ chế thiếu dữ liệu) |
| Phát hiện ngoại lai và mã hoá đặc trưng đầu vào | Chương 2, mục 2 và mục 5 |
| Lựa chọn đặc trưng kèm đánh giá CV F1-score | Chương 2, mục 6 (Hình 6.1: F1 theo số lượng đặc trưng) |
| Text EDA kèm phân tích Zipf | Chương 3 |
| Pipeline chuẩn hoá và so sánh tokenization qua OOV rate | Chương 4, mục 1 và 2 |
| Vector hoá với silhouette score và Sentence Transformer | Chương 4, mục 5 và 6 |
| Mã sạch, có chú thích, tái sản xuất được | Hằng số `RANDOM_STATE` cố định; hàm tải dữ liệu dùng chung trong `data_utils.py`; phiên bản thư viện trong `requirements.txt`; lệnh chạy lại từng chương trong `README.md` |
| Repository cá nhân, cấu trúc book và README đầy đủ | Cấu trúc thư mục theo gợi ý của đề; `README.md` có thông tin sinh viên, mô tả dữ liệu, link dữ liệu và hướng dẫn build |
| Các chương báo cáo: phân tích so sánh, thảo luận | Mục "Nhận xét", "Hạn chế" và "Tổng kết" của mỗi chương, và chương này |
