# Tiền xử lý dữ liệu: Phân tích thống kê, thiết kế pipeline và đánh giá tác động

Đồ án cá nhân môn **Khai thác dữ liệu và Ứng dụng**, HCMUS.
Đề bài: <https://hcmus-cs-ta.github.io/lab-book/data-mining/projects/preprocessing/>

- **Họ tên:** Phạm Trần Anh Quân
- **MSSV:** 24127226
- **Jupyter Book (GitHub Pages):** <https://24127226.github.io/24127226-preprocessing/>

## Lựa chọn loại dữ liệu

| Phần | Loại dữ liệu | Dataset |
|---|---|---|
| (a) | **Tabular** | Rain in Australia (`weatherAUS`) |
| (b) | **Text** | IMDB 50K Movie Reviews |

## Mô tả dataset

### (a) Rain in Australia (weatherAUS)

- **Nguồn:** Kaggle, <https://www.kaggle.com/datasets/jsphyg/weather-dataset-rattle-package>
- **Kích thước:** 145,460 dòng × 23 cột, là số liệu thời tiết hằng ngày tại 49 trạm đo ở Úc (11/2007–6/2017).
- **Thuộc tính:** 16 cột số (nhiệt độ, độ ẩm, áp suất, gió, nắng, mây...), 5 cột phân loại (`Location`, 3 cột hướng gió, `RainToday`), 1 cột ngày và cột nhãn `RainTomorrow`.
- **Nhãn dự đoán:** `RainTomorrow` (Yes/No). Lớp "Yes" chiếm khoảng 22%, tức là dữ liệu mất cân bằng.
- **Dữ liệu thiếu:** nhiều cột thiếu trên 5% (ví dụ Sunshine, Evaporation, Cloud9am, Cloud3pm).

### (b) IMDB 50K Movie Reviews

- **Nguồn:** Hugging Face, <https://huggingface.co/datasets/stanfordnlp/imdb>
- **Kích thước:** 50,000 bài review phim tiếng Anh (25,000 train + 25,000 test).
- **Nhãn:** `positive` / `negative`, cân bằng 50/50.

Dữ liệu **không** được lưu trong repo. Notebook tự tải về thư mục `data/raw/` khi chạy lần đầu (xem `book/data_utils.py`).

## Cấu trúc repo

```
.
├── README.md
├── requirements.txt        # phiên bản chính xác của các thư viện
├── book/                   # mã nguồn Jupyter Book
│   ├── myst.yml            # cấu hình book và mục lục
│   ├── index.md            # trang bìa
│   ├── thuat_ngu.md        # bảng thuật ngữ
│   ├── data_utils.py       # hàm tải và chuẩn bị dữ liệu
│   ├── favicon.ico         # biểu tượng của trang web
│   ├── 01_EDA_tabular.ipynb
│   ├── 02_preprocessing_tabular.ipynb
│   ├── 03_EDA_text.ipynb
│   ├── 04_preprocessing_text.ipynb
│   └── report.md
└── data/                   # KHÔNG commit, được tạo tự động
    ├── raw/
    └── processed/
```

## Cài đặt môi trường

Yêu cầu Python 3.13 và Node.js ≥ 20 (Jupyter Book 2 cần Node.js để build).

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

pip install -r requirements.txt
```

## Chạy notebook và build book

```bash
# 1. Chạy lại các notebook theo thứ tự (tải dữ liệu và tạo kết quả)
cd book
jupyter nbconvert --to notebook --execute --inplace 01_EDA_tabular.ipynb
jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=7200 02_preprocessing_tabular.ipynb
jupyter nbconvert --to notebook --execute --inplace 03_EDA_text.ipynb
jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=7200 04_preprocessing_text.ipynb

# 2. Build book thành HTML (dùng kết quả đã lưu trong notebook, không chạy lại)
jupyter book build --html

# 3. Xem thử ở máy
jupyter book start
```

Thời gian chạy tham khảo trên máy tính cá nhân (CPU 2 nhân, không có GPU): Chương 1 khoảng 2 phút, Chương 2 khoảng 30 phút, Chương 3 khoảng 1 phút, Chương 4 khoảng 30 phút. Chương 2 lưu dữ liệu đã tiền xử lý vào `data/processed/weather_train.parquet` và `data/processed/weather_test.parquet`; Chương 4 lưu `data/processed/imdb_train.parquet` và `data/processed/imdb_test.parquet`.

## Ghi chú về thư viện

Các notebook dùng thư viện trong danh sách đề bài cho phép (mục "Yêu cầu kỹ thuật" của đề): numpy, pandas, matplotlib, seaborn, scikit-learn, scipy, statsmodels, missingno, imbalanced-learn, nltk, thư viện tải dữ liệu của Kaggle và Hugging Face, và PyTorch (thư viện deep learning được phép).

Hai thư viện ngoài danh sách đó được dùng vì chính yêu cầu của đề bài nêu tên chúng (phần "Dữ liệu văn bản", mục "Các kỹ thuật tiền xử lý và phân tích tác động"):

- `tokenizers` của HuggingFace (Chương 4, mục 2): đề yêu cầu "subword dùng BPE bằng thư viện tokenizers của HuggingFace";
- `sentence-transformers` (Chương 4, mục 6): đề yêu cầu dùng mô hình "all-MiniLM-L6-v2 từ sentence-transformers".

Trợ giảng cũng đã xác nhận trên diễn đàn môn học rằng các thư viện của Hugging Face được phép sử dụng trong đồ án này.

Các phương pháp mà đề yêu cầu nhưng không có trong các thư viện được phép đều được tự cài đặt:

- UMAP (Chương 2, mục 6.5): tự cài đặt bằng numpy, scipy và scikit-learn theo bài báo gốc;
- Word2Vec (Chương 4, mục 5.2): tự cài đặt bằng PyTorch;
- word cloud (Chương 3, mục 3.4): tự vẽ bằng matplotlib.

## Tài nguyên tải về khi chạy

Lần chạy đầu tiên, notebook tự tải các tài nguyên sau về `data/raw/`. Các nguồn đều công khai, không cần đăng nhập Kaggle hay Hugging Face.

| Tài nguyên | Dùng ở | Nguồn | Lưu vào |
|---|---|---|---|
| Bộ dữ liệu weatherAUS | Chương 1, 2 | [Kaggle: jsphyg/weather-dataset-rattle-package](https://www.kaggle.com/datasets/jsphyg/weather-dataset-rattle-package) | `data/raw/weatherAUS.csv` |
| Bộ dữ liệu IMDB | Chương 3, 4 | [Hugging Face: stanfordnlp/imdb](https://huggingface.co/datasets/stanfordnlp/imdb) | `data/raw/imdb.parquet` |
| Dữ liệu NLTK: `punkt_tab` (tách câu), `stopwords`, `wordnet`, `omw-1.4` | Chương 3, 4 | [NLTK Data](https://www.nltk.org/data.html) | `data/raw/nltk_data/` |
| Mô hình `all-MiniLM-L6-v2` (khoảng 90 MB) | Chương 4, mục 6 | [Hugging Face: sentence-transformers/all-MiniLM-L6-v2](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2) | `data/raw/models/` |

## Tài liệu tham khảo

- J. Han, M. Kamber, J. Pei. *Data Mining: Concepts and Techniques*, 3rd ed., Morgan Kaufmann, 2011.
- Tài liệu của scikit-learn, statsmodels, imbalanced-learn, Hugging Face.
