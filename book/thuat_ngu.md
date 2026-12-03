# Thuật ngữ

Trang này tổng hợp các thuật ngữ dùng trong sách, kèm giải thích ngắn gọn bằng lời thường. Mỗi thuật ngữ cũng được giải thích kỹ hơn ngay tại chỗ nó xuất hiện lần đầu trong các chương.

## Dữ liệu

Thuộc tính (*attribute*, *feature*)
: Một cột của bảng dữ liệu, ví dụ nhiệt độ, lượng mưa, tên trạm.

Thuộc tính số (*numeric attribute*)
: Thuộc tính có giá trị là con số đo được, có thể cộng trừ và tính trung bình. Ví dụ: nhiệt độ, độ ẩm.

Thuộc tính phân loại (*categorical attribute*)
: Thuộc tính có giá trị là một cái tên hay một nhóm, chỉ dùng để phân loại. Ví dụ: tên trạm, hướng gió.

Nhãn (*label*)
: Cột mà mô hình cần dự đoán. Trong sách này là `RainTomorrow` (ngày mai có mưa không).

Học có giám sát (*supervised learning*)
: Cách học trong đó mô hình học từ các ví dụ đã có sẵn đáp án (nhãn), rồi dùng quy luật học được để dự đoán cho dữ liệu mới.

Ô bị thiếu (*missing value*), `NaN`
: Ô không có số liệu. `NaN` là viết tắt của *Not a Number*.

Mất cân bằng lớp (*class imbalance*)
: Khi một giá trị của nhãn chiếm áp đảo các giá trị khác. Ví dụ: số ngày không mưa nhiều gấp khoảng 3.5 lần số ngày mưa.

Okta
: Đơn vị đo độ che phủ mây theo phần tám bầu trời: 0 là trời quang hoàn toàn, 8 là mây che kín.

## Thống kê mô tả

Trung bình (*mean*)
: Tổng các giá trị chia cho số giá trị. Dễ bị vài giá trị cực đoan kéo lệch.

Trung vị (*median*)
: Giá trị đứng giữa khi xếp các giá trị từ nhỏ đến lớn. Không bị giá trị cực đoan kéo lệch.

Độ lệch chuẩn (*standard deviation*)
: Mức độ các giá trị phân tán quanh trung bình. Càng lớn thì dữ liệu càng trải rộng.

Tứ phân vị (*quartiles*)
: Ba giá trị chia dữ liệu đã sắp xếp thành bốn phần bằng nhau: 25%, 50% (trung vị) và 75%.

IQR (*interquartile range*)
: Khoảng cách giữa tứ phân vị 75% và 25%. Cho biết độ trải rộng của 50% giá trị ở giữa.

Phân phối (*distribution*)
: Cách các giá trị của một cột phân bố: giá trị nào thường gặp, giá trị nào hiếm gặp.

Histogram
: Biểu đồ cột cho thấy phân phối: chia khoảng giá trị thành các đoạn bằng nhau, chiều cao mỗi cột là số giá trị rơi vào đoạn đó.

KDE (*kernel density estimate*)
: Đường cong mượt ước lượng hình dạng của phân phối, thường vẽ chồng lên histogram.

Phân phối chuẩn (*normal distribution*)
: Phân phối có hình chuông, đối xứng quanh trung bình. Khoảng 68%, 95% và 99.7% giá trị nằm trong khoảng cách trung bình 1, 2 và 3 lần độ lệch chuẩn.

Độ lệch (*skewness*)
: Đo mức bất đối xứng của phân phối. Bằng 0 là đối xứng; dương là có đuôi dài bên phải (vài giá trị rất lớn); âm là có đuôi dài bên trái.

Độ nhọn dư (*excess kurtosis*)
: Đo độ nặng của đuôi so với phân phối chuẩn. Dương là có nhiều giá trị cực đoan hơn phân phối chuẩn; âm là ít hơn.

Q-Q plot
: Biểu đồ so sánh dữ liệu với phân phối chuẩn: nếu dữ liệu có phân phối chuẩn, các điểm nằm trên một đường thẳng.

## Kiểm định thống kê

Giả thuyết không ($H_0$)
: Phương án "không có gì đặc biệt" mà kiểm định tạm tin là đúng, ví dụ "cột này có phân phối chuẩn".

Giả thuyết đối ($H_1$)
: Phương án ngược lại với $H_0$.

p-value
: Xác suất thu được dữ liệu "lạ" ít nhất như dữ liệu thực tế, nếu $H_0$ đúng. p-value càng nhỏ thì bằng chứng chống lại $H_0$ càng mạnh.

Mức ý nghĩa ($\alpha$)
: Ngưỡng để kết luận. Nếu p-value nhỏ hơn $\alpha$ (thường là 0.05) thì bác bỏ $H_0$. $\alpha$ cũng là tỉ lệ chấp nhận kết luận nhầm khi $H_0$ thật ra đúng.

Bậc tự do (*degrees of freedom*)
: Tham số của một số phân phối dùng trong kiểm định (như Chi-square). Với kiểm định Chi-square, nếu $H_0$ đúng thì thống kê kiểm định dao động quanh giá trị bằng số bậc tự do.

Kiểm định Shapiro-Wilk
: Kiểm định xem dữ liệu có phân phối chuẩn không, dùng khi có không quá 5,000 giá trị.

Kiểm định D'Agostino-Pearson
: Kiểm định xem dữ liệu có phân phối chuẩn không dựa trên độ lệch và độ nhọn, dùng khi có trên 5,000 giá trị.

Kiểm định Chi-square về tính độc lập
: Kiểm định xem hai thuộc tính phân loại có liên quan đến nhau không, bằng cách so sánh số đếm thực tế với số đếm kỳ vọng nếu chúng độc lập.

Cramér's V
: Đo độ mạnh của mối liên quan giữa hai thuộc tính phân loại, từ 0 (độc lập) đến 1 (phụ thuộc hoàn toàn).

## Tương quan

Hệ số tương quan (*correlation coefficient*)
: Con số từ −1 đến 1 đo mức độ hai đại lượng tăng giảm cùng nhau. Gần 1 là cùng tăng, gần −1 là ngược nhau, gần 0 là không liên quan.

Tương quan Pearson
: Hệ số tương quan đo quan hệ theo đường thẳng, tính trên giá trị gốc. Dễ bị giá trị cực đoan chi phối.

Tương quan Spearman
: Hệ số tương quan tính trên thứ hạng của dữ liệu. Đo quan hệ cùng tăng hoặc cùng giảm, không cần theo đường thẳng, và không bị giá trị cực đoan chi phối.

Heatmap
: Bảng tô màu, mỗi ô có màu đậm nhạt theo giá trị của nó.

Đa cộng tuyến (*multicollinearity*)
: Hiện tượng hai hay nhiều cột gần như mang cùng một thông tin, ví dụ có hệ số tương quan trên 0.9.

VIF (*Variance Inflation Factor*)
: Chỉ số cho biết một cột có thể được dự đoán tốt đến đâu từ tất cả các cột còn lại. VIF lớn là dấu hiệu đa cộng tuyến.

Hiệp phương sai (*covariance*)
: Đo mức độ hai cột cùng biến thiên, giống hệ số tương quan nhưng chưa được chuẩn hoá về đoạn [−1, 1].

## Dữ liệu thiếu

Điền ô thiếu (*imputation*)
: Thay ô bị thiếu bằng một giá trị ước lượng.

MCAR (*Missing Completely At Random*)
: Dữ liệu thiếu hoàn toàn ngẫu nhiên, không liên quan đến bất kỳ thông tin nào.

MAR (*Missing At Random*)
: Việc thiếu phụ thuộc vào một thông tin khác quan sát được, ví dụ phụ thuộc vào trạm đo.

MNAR (*Missing Not At Random*)
: Việc thiếu phụ thuộc vào chính giá trị bị thiếu. Không thể kiểm chứng chỉ từ dữ liệu.

Tương quan vị trí thiếu (*nullity correlation*)
: Hệ số tương quan giữa hai cột chỉ báo "có thiếu hay không" (1 nếu ô bị thiếu, 0 nếu có số liệu). Gần 1 nghĩa là hai cột hầu như luôn thiếu cùng lúc.

Thiếu có cấu trúc (*structurally missing*)
: Ô bị thiếu vì giá trị không tồn tại, chứ không phải vì bị mất. Ví dụ: hướng gió khi trời lặng gió.

Kiểu thiếu (*missing pattern*)
: Tập hợp các cột bị thiếu trong một dòng. Những dòng thiếu cùng một tập cột có cùng kiểu thiếu.

Little's MCAR test
: Kiểm định xem dữ liệu có thiếu hoàn toàn ngẫu nhiên (MCAR) không, bằng cách so sánh trung bình của các nhóm dòng có kiểu thiếu khác nhau.

Thuật toán EM (*Expectation–Maximization*)
: Thuật toán lặp để ước lượng trung bình và hiệp phương sai khi có ô thiếu: luân phiên đoán giá trị ô thiếu (bước E) và tính lại các ước lượng (bước M) cho đến khi ổn định.

kNN imputation
: Điền ô thiếu bằng giá trị của những dòng giống nhất với dòng bị thiếu.

MICE (*Multiple Imputation by Chained Equations*)
: Điền ô thiếu bằng cách dự đoán lần lượt từng cột từ các cột còn lại, lặp nhiều vòng cho đến khi ổn định.

## Tiền xử lý và đánh giá mô hình

Chuẩn hoá dữ liệu (*scaling*, *normalization*)
: Biến đổi giá trị của các cột về một thang đo chung, để không cột nào lấn át chỉ vì có con số lớn hơn. Khác với khái niệm "phân phối chuẩn".

Min-Max
: Phương pháp chuẩn hoá đưa giá trị về đoạn [0, 1]: giá trị nhỏ nhất thành 0, lớn nhất thành 1.

Z-score
: Phương pháp chuẩn hoá tính "giá trị cao hơn trung bình bao nhiêu lần độ lệch chuẩn".

Robust scaling
: Phương pháp chuẩn hoá giống Z-score nhưng dùng trung vị và IQR, nên không bị giá trị cực đoan kéo lệch.

Quantile transform
: Phương pháp chuẩn hoá đổi mỗi giá trị thành thứ hạng phần trăm, rồi đổi sang giá trị tương ứng của phân phối chuẩn.

Mã hoá (*encoding*)
: Đổi thuộc tính phân loại thành con số để mô hình sử dụng được.

Accuracy
: Tỉ lệ dự đoán đúng trên tổng số dự đoán. Dễ gây hiểu lầm khi dữ liệu mất cân bằng lớp.

Precision
: Trong những lần mô hình dự đoán "có", bao nhiêu phần trăm là đúng.

Recall
: Trong những trường hợp thật sự "có", mô hình phát hiện được bao nhiêu phần trăm.

F1-score
: Trung bình điều hoà của Precision và Recall, chỉ cao khi cả hai cùng cao.

Chia phân tầng (*stratified split*)
: Cách chia dữ liệu thành phần huấn luyện và phần kiểm tra sao cho tỉ lệ các lớp của nhãn được giữ nguyên ở cả hai phần.

Tập huấn luyện, tập kiểm tra (*train*, *test*)
: Tập huấn luyện dùng để học, kể cả để các bước tiền xử lý "học" tham số (ví dụ giá trị trung bình để điền ô thiếu). Tập kiểm tra được cất đi, chỉ dùng để đánh giá kết quả cuối cùng.

Rò rỉ dữ liệu (*data leakage*)
: Lỗi để mô hình gián tiếp "nhìn thấy" thông tin mà lúc dự báo thật không thể có, ví dụ dùng tập kiểm tra để tính tham số tiền xử lý, hay dùng thông tin của tương lai. Kết quả đánh giá sẽ đẹp hơn thực tế.

Kiểm định chéo (*cross-validation*)
: Chia dữ liệu thành nhiều phần, lần lượt lấy mỗi phần làm "đề thi thử" và các phần còn lại để học, rồi lấy trung bình kết quả.

Logistic Regression
: Mô hình phân loại tuyến tính, tính xác suất thuộc lớp "có" bằng hàm $1 / (1 + e^{-(\beta_0 + \beta_1 x_1 + \dots)})$.

ROC-AUC
: Xác suất mô hình chấm điểm một trường hợp "có" cao hơn một trường hợp "không", khi chọn ngẫu nhiên mỗi loại một trường hợp. Không phụ thuộc ngưỡng quyết định; đoán mò được 0.5.

PR-AUC (*average precision*)
: Precision trung bình khi lần lượt hạ ngưỡng quyết định từ cao xuống thấp. Không phụ thuộc ngưỡng, đặc biệt nhạy với lớp hiếm; đoán mò được bằng tỉ lệ của lớp "có".

F1-macro
: Trung bình cộng F1 của các lớp, coi các lớp quan trọng ngang nhau.

RMSE, NRMSE
: RMSE là căn bậc hai của trung bình bình phương sai số, có cùng đơn vị với dữ liệu. NRMSE là RMSE chia cho độ lệch chuẩn của cột, không có đơn vị; NRMSE bằng khoảng 1 nghĩa là sai ngang việc luôn đoán bằng trung bình.

Bootstrap
: Lấy mẫu ngẫu nhiên **có hoàn lại** từ chính dữ liệu đang có để tạo nhiều bộ dữ liệu giả cùng kích thước, rồi tính lại một con số trên từng bộ. Độ dao động của con số qua các bộ cho biết nó có thể thay đổi bao nhiêu chỉ do may rủi.

Khoảng tin cậy 95% (*95% confidence interval*)
: Khoảng giá trị mà con số cần ước lượng nhiều khả năng nằm trong đó. Với bootstrap, đó là khoảng chứa 95% số kết quả ở giữa. Nếu khoảng tin cậy của một chênh lệch không chứa 0, chênh lệch đó khó giải thích bằng may rủi.

Dự báo ngắn hạn
: Ở đồ án này: dự báo có mưa từ 9 giờ sáng hôm nay đến 9 giờ sáng mai hay không, khi đã biết số liệu đo trong ngày hôm nay, kể cả số liệu buổi chiều nằm trong chính khoảng thời gian đó (Chương 1, mục 3.6).

## Ngoại lai

Ngoại lai (*outlier*)
: Giá trị khác hẳn phần lớn dữ liệu. Có thể là lỗi, nhưng cũng có thể là hiện tượng thật nhưng hiếm.

Isolation Forest
: Phát hiện ngoại lai bằng cách chia đôi dữ liệu ngẫu nhiên liên tục; điểm bất thường bị tách riêng ra sau rất ít lần chia.

LOF (*Local Outlier Factor*)
: So mật độ quanh một điểm với mật độ quanh các láng giềng của nó; điểm thưa hơn hẳn láng giềng là ngoại lai.

DBSCAN
: Gom các vùng dày đặc thành cụm; điểm không thuộc vùng dày đặc nào được coi là nhiễu, tức ngoại lai.

Hệ số Jaccard
: Độ chồng chéo giữa hai tập hợp: số phần tử chung chia cho số phần tử của phần gộp, từ 0 (không chung) đến 1 (trùng hoàn toàn).

Kiểm định Kolmogorov-Smirnov (KS)
: Kiểm định so sánh hai phân phối bằng khoảng cách lớn nhất $D$ giữa hai đường tích luỹ.

## Chuẩn hoá và mã hoá

Kiểm định Levene
: Kiểm định xem các nhóm có độ phân tán bằng nhau không (đồng nhất phương sai). Phiên bản dùng trung vị chịu được dữ liệu lệch.

Violin plot
: Biểu đồ vẽ đường KDE đối xứng hai bên như thân cây đàn, kèm các vạch tứ phân vị, cho thấy hình dạng phân phối.

One-Hot Encoding
: Mỗi giá trị của thuộc tính phân loại thành một cột 0/1.

Bẫy biến giả (*dummy variable trap*)
: Khi giữ đủ mọi cột One-Hot, tổng các cột luôn bằng 1 nên mỗi cột tính được từ các cột còn lại: đa cộng tuyến hoàn hảo. Bỏ một cột mỗi nhóm sẽ tránh được.

Ordinal Encoding
: Đánh số thứ tự 0, 1, 2, ... cho các giá trị.

Target Encoding (*mean encoding*)
: Thay mỗi giá trị bằng tỉ lệ của lớp "có" trong nhóm đó, có làm trơn với tỉ lệ chung.

Cross-fitting
: Mã hoá mỗi phần dữ liệu bằng thông tin tính từ các phần còn lại, để không dùng nhãn của chính dòng đó. Bắt buộc với Target Encoding để chống rò rỉ.

Binary Encoding
: Đánh số thứ tự cho các giá trị, rồi viết số đó dưới dạng nhị phân, mỗi chữ số nhị phân một cột. Thuộc tính có $K$ giá trị chỉ cần khoảng $\log_2 K$ cột.

Frequency Encoding
: Thay mỗi giá trị bằng tần suất xuất hiện của nó.

Mã hoá vòng tròn (*circular encoding*)
: Đổi giá trị có tính vòng tròn (hướng la bàn, tháng, giờ) thành góc $\theta$ rồi dùng cặp $(\sin\theta, \cos\theta)$, để hai giá trị kề nhau trên vòng tròn có toạ độ gần nhau.

## Chọn lọc và giảm chiều đặc trưng

ANOVA F-test
: So sánh giá trị trung bình của một đặc trưng giữa các lớp; thống kê $F$ càng lớn thì các lớp càng khác nhau rõ.

Mutual Information
: Lượng thông tin về nhãn mà một đặc trưng mang lại; bắt được mọi kiểu quan hệ, kể cả không theo một chiều. Bằng 0 khi đặc trưng và nhãn độc lập.

Độ quan trọng đặc trưng (*feature importance*)
: Với Random Forest và Gradient Boosting, là tổng mức giảm độ "lẫn lộn" của các nút trong cây khi chia theo đặc trưng đó.

RFE (*Recursive Feature Elimination*)
: Lần lượt bỏ đi đặc trưng kém quan trọng nhất rồi huấn luyện lại; kết hợp kiểm định chéo để chọn số đặc trưng tốt nhất.

Quy tắc một sai số chuẩn (*one-standard-error rule*)
: Chọn mô hình gọn nhất có hiệu quả không kém mô hình tốt nhất quá một sai số chuẩn.

PCA (*Principal Component Analysis*)
: Tìm các hướng mà dữ liệu trải rộng nhất rồi chiếu dữ liệu lên các hướng đó; phép giảm chiều tuyến tính.

t-SNE, UMAP
: Các phương pháp giảm chiều phi tuyến để trực quan hoá: sắp xếp các điểm trên mặt phẳng sao cho những điểm gần nhau trong không gian gốc vẫn gần nhau. Trong sách này, UMAP được tự cài đặt (Chương 2, mục 6.5).

Trustworthiness
: Thước đo chất lượng của một hình chiếu, từ 0 đến 1: hình chiếu càng ít đặt cạnh nhau những điểm vốn ở xa nhau trong không gian gốc thì giá trị càng gần 1.

## Mất cân bằng lớp

Trọng số lớp (*class weight*)
: Khi học, tính các trường hợp của lớp hiếm "nặng" hơn, thay vì thêm bớt dữ liệu.

Random Under-sampling
: Bỏ ngẫu nhiên bớt dữ liệu của lớp đông cho đến khi các lớp bằng nhau.

SMOTE
: Tạo thêm dữ liệu nhân tạo cho lớp hiếm, mỗi điểm mới nằm trên đoạn thẳng nối một điểm của lớp hiếm với một láng giềng cùng lớp.

ADASYN
: Như SMOTE, nhưng tạo nhiều điểm hơn ở vùng khó, nơi điểm của lớp hiếm bị bao quanh bởi nhiều điểm của lớp đông.

Pipeline
: Chuỗi các bước xử lý được gói lại thành một đối tượng: học tham số trên dữ liệu train rồi áp dụng đúng các bước đó cho dữ liệu mới.

## Dữ liệu văn bản

Token, type
: Token là một lần xuất hiện của một đơn vị văn bản (thường là một từ); type là một đơn vị khác nhau. Câu "the cat saw the dog" có 5 token và 4 type.

Tokenization
: Việc cắt văn bản thành các token. Có thể cắt theo từ (*word-level*), theo câu (*sentence-level*), theo ký tự (*character-level*) hoặc theo mảnh từ (*subword*).

BPE (*Byte-Pair Encoding*)
: Cách tách theo mảnh từ: bắt đầu từ các ký tự, lặp lại việc gộp cặp token đứng cạnh nhau hay gặp nhất, đến khi từ vựng đạt kích thước định trước. Từ phổ biến thành một token, từ hiếm được ghép từ nhiều mảnh.

OOV (*out-of-vocabulary*)
: Token của dữ liệu mới không có trong từ vựng xây dựng từ dữ liệu huấn luyện. Tỉ lệ OOV càng cao thì càng nhiều thông tin bị mất.

Stop words
: Những từ rất phổ biến, thường được coi là ít mang nghĩa, như "the", "is", "and". Danh sách stop words của NLTK có cả các từ phủ định như "not", "no".

Type-token ratio (TTR)
: Số type chia cho số token, dùng để đo độ phong phú từ vựng. TTR giảm khi văn bản dài ra, nên chỉ so sánh được giữa các văn bản cùng độ dài.

Định luật Zipf
: Từ đứng hạng $r$ theo tần suất có tần suất xấp xỉ tỉ lệ với $1 / r^{s}$, với $s$ gần 1. Trên đồ thị log-log, các điểm nằm gần một đường thẳng có hệ số góc $-s$.

Định luật Heaps
: Số type tăng chậm dần khi số token tăng: đọc gấp 10 lần số token thì số type tăng ít hơn 10 lần nhiều.

Kiểm định Mann-Whitney U
: Kiểm định so sánh hai nhóm dựa trên thứ hạng, không cần giả định phân phối chuẩn. Đi kèm thước đo độ lớn CL: xác suất một phần tử chọn ngẫu nhiên của nhóm này lớn hơn một phần tử của nhóm kia.

Log-ratio
: Logarit của tỉ số tần suất tương đối của một từ ở hai lớp. Dương nghĩa là từ nghiêng về lớp thứ nhất, âm là nghiêng về lớp thứ hai.

Word cloud
: Hình vẽ các từ với cỡ chữ tỉ lệ với độ quan trọng của từ, thường là tần suất. Chỉ dùng để minh hoạ.

Stemming, lemmatization
: Hai cách đưa từ về dạng gốc. Stemming cắt đuôi từ theo quy tắc (Porter, Snowball), kết quả có thể không phải từ có thật; lemmatization tra từ điển để ra dạng gốc có thật (WordNet).

Collision rate
: Tỉ lệ các từ khác nhau trong từ vựng bị đưa về cùng một dạng gốc với ít nhất một từ khác.

Mutual Information (MI)
: Lượng thông tin về nhãn mà ta biết thêm khi biết một đặc trưng, ví dụ một từ có xuất hiện trong văn bản hay không. Bằng 0 khi hai thứ không liên quan.

Naive Bayes
: Mô hình phân loại dùng công thức Bayes, với giả định các từ xuất hiện độc lập với nhau khi đã biết lớp.

Bag of Words (BoW)
: Biểu diễn văn bản bằng số lần xuất hiện của từng từ, bỏ qua thứ tự.

TF-IDF
: Biểu diễn văn bản bằng số lần xuất hiện của từ, nhân với một trọng số giảm dần theo số văn bản chứa từ đó, để từ xuất hiện ở mọi văn bản có trọng số thấp.

N-gram
: Cụm $n$ từ liên tiếp. Ví dụ, các 2-gram của "not good at all" là "not good", "good at", "at all".

Độ thưa (*sparsity*)
: Tỉ lệ ô bằng 0 trong ma trận văn bản × đặc trưng.

Word2Vec
: Phương pháp học cho mỗi từ một vector ngắn, sao cho những từ hay xuất hiện trong ngữ cảnh giống nhau có vector gần nhau.

Cosine similarity
: Cosin của góc giữa hai vector: 1 khi cùng hướng, 0 khi vuông góc. Dùng để đo độ giống nhau giữa hai văn bản.

Silhouette score
: Thước đo mức độ các nhóm tách biệt, từ −1 đến 1: gần 1 khi mỗi điểm gần nhóm của nó hơn hẳn nhóm khác.

K-Means
: Thuật toán chia dữ liệu thành $k$ cụm bằng cách lặp lại hai bước: gán mỗi điểm vào tâm cụm gần nhất, rồi đặt lại tâm cụm là trung bình các điểm trong cụm.

ARI (*Adjusted Rand Index*)
: Thước đo mức trùng khớp giữa hai cách chia nhóm: 1 là trùng hoàn toàn, 0 là trùng ngang mức ngẫu nhiên.

Linear SVM
: Mô hình phân loại tìm siêu phẳng tách hai lớp với khoảng cách lề lớn nhất đến các điểm gần nhất của mỗi lớp.

Sentence Transformer
: Mô hình mạng nơ-ron đã được huấn luyện sẵn để biến cả một đoạn văn thành một vector, sao cho các đoạn văn cùng nghĩa có vector gần nhau.
