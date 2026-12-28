# Code mẫu minh họa cấu trúc đồ án để tham khảo cách tổ chức thư mục, không phải source đầy đủ của sản phẩm. Bản đầy đủ kèm báo cáo Word, slide và hướng dẫn cài đặt xem tại https://hotrolaptrinh.github.io/

"""Kết nối SQLite cho bản mẫu. Bản đồ án thật có thể thay bằng MySQL/PostgreSQL."""
import sqlite3
from pathlib import Path

DUONG_DAN_DB = Path(__file__).with_name("quanly.db")


def ket_noi() -> sqlite3.Connection:
    conn = sqlite3.connect(DUONG_DAN_DB)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def khoi_tao_bang() -> None:
    with ket_noi() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS lich_ve_sinh (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                ten TEXT NOT NULL,
                mo_ta TEXT,
                gia REAL NOT NULL DEFAULT 0,
                so_luong INTEGER NOT NULL DEFAULT 0,
                trang_thai INTEGER NOT NULL DEFAULT 1,
                ngay_tao TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
            """
        )
        conn.execute(
            "CREATE INDEX IF NOT EXISTS idx_lich_ve_sinh_ten ON lich_ve_sinh(ten)"
        )
