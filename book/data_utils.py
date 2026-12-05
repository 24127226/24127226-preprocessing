"""Hàm tải và chuẩn bị dữ liệu cho đồ án.

Đề yêu cầu không đẩy dữ liệu thô lên repo, nên mỗi notebook gọi các hàm ở đây.
Lần chạy đầu tiên sẽ tải dữ liệu về `data/raw/`; các lần sau đọc lại từ file đã có.
"""

import contextlib
import io
import shutil
import warnings
from pathlib import Path

import pandas as pd

# Thư mục gốc của repo (file này nằm trong book/, nên lùi lên 1 cấp)
ROOT = Path(__file__).resolve().parent.parent
DATA_RAW = ROOT / "data" / "raw"
DATA_PROCESSED = ROOT / "data" / "processed"

RANDOM_STATE = 42  # dùng chung cho mọi thao tác ngẫu nhiên để kết quả tái lập được


def _quietly(func, *args, **kwargs):
    """Gọi hàm tải dữ liệu mà không in thanh tiến trình và cảnh báo hiển thị vào notebook.

    Nếu tải thất bại, lỗi vẫn được báo bình thường.
    """
    with warnings.catch_warnings(), contextlib.redirect_stderr(io.StringIO()):
        warnings.simplefilter("ignore")
        return func(*args, **kwargs)


def _download_weather() -> Path:
    """Tải bộ weatherAUS từ Kaggle bằng kagglehub; trả về thư mục chứa file CSV vừa tải."""
    import kagglehub  # nạp bên trong hàm để cảnh báo lúc nạp thư viện cũng được ẩn

    return Path(kagglehub.dataset_download("jsphyg/weather-dataset-rattle-package"))


def _download_imdb():
    """Tải bộ IMDB (stanfordnlp/imdb) từ Hugging Face; trả về DatasetDict (đồ án dùng phần train và test)."""
    from datasets import load_dataset

    return load_dataset("stanfordnlp/imdb")


def load_weather() -> pd.DataFrame:
    """Tải bộ Rain in Australia (weatherAUS) từ Kaggle và trả về DataFrame."""
    path = DATA_RAW / "weatherAUS.csv"
    if not path.exists():
        DATA_RAW.mkdir(parents=True, exist_ok=True)
        download_dir = _quietly(_download_weather)
        shutil.copy(download_dir / "weatherAUS.csv", path)
    return pd.read_csv(path, parse_dates=["Date"])


NLTK_DATA = DATA_RAW / "nltk_data"
NLTK_RESOURCES = {"punkt_tab": "tokenizers/punkt_tab", "stopwords": "corpora/stopwords",
                  "wordnet": "corpora/wordnet", "omw-1.4": "corpora/omw-1.4"}


def ensure_nltk_data() -> None:
    """Tải các gói dữ liệu của NLTK (tách câu, stop words, WordNet) vào data/raw/nltk_data nếu chưa có."""
    import nltk

    if str(NLTK_DATA) not in nltk.data.path:
        nltk.data.path.insert(0, str(NLTK_DATA))
    for package, resource in NLTK_RESOURCES.items():
        try:
            nltk.data.find(resource)
        except LookupError:
            NLTK_DATA.mkdir(parents=True, exist_ok=True)
            _quietly(nltk.download, package, download_dir=str(NLTK_DATA), quiet=True)


def load_sentence_model(name: str = "sentence-transformers/all-MiniLM-L6-v2"):
    """Tải mô hình Sentence Transformer về data/raw/models ở lần chạy đầu tiên."""
    import os

    os.environ.setdefault("HF_HUB_DISABLE_PROGRESS_BARS", "1")
    os.environ.setdefault("TOKENIZERS_PARALLELISM", "false")

    def _load():
        from sentence_transformers import SentenceTransformer

        return SentenceTransformer(name, device="cpu", cache_folder=str(DATA_RAW / "models"))

    return _quietly(_load)


def load_imdb() -> pd.DataFrame:
    """Tải bộ IMDB 50K từ Hugging Face; trả về DataFrame với cột text, label, split."""
    path = DATA_RAW / "imdb.parquet"
    if not path.exists():
        DATA_RAW.mkdir(parents=True, exist_ok=True)
        ds = _quietly(_download_imdb)
        parts = []
        for split in ["train", "test"]:
            part = ds[split].to_pandas()
            part["split"] = split
            parts.append(part)
        df = pd.concat(parts, ignore_index=True)
        df["label"] = df["label"].map({0: "negative", 1: "positive"})
        df.to_parquet(path, index=False)
    return pd.read_parquet(path)
