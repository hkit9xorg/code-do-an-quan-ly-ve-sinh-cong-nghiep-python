# Code mẫu minh họa cấu trúc đồ án để tham khảo cách tổ chức thư mục, không phải source đầy đủ của sản phẩm. Bản đầy đủ kèm báo cáo Word, slide và hướng dẫn cài đặt xem tại https://hotrolaptrinh.github.io/

"""Model và thao tác CRUD minh họa cho lịch vệ sinh."""
from dataclasses import dataclass

from database import ket_noi


@dataclass
class LichVeSinh:
    ten: str
    mo_ta: str = ""
    gia: float = 0
    so_luong: int = 0
    trang_thai: bool = True
    id: int | None = None

    def kiem_tra(self) -> None:
        if not self.ten.strip():
            raise ValueError("Tên lịch vệ sinh không được để trống.")
        if self.gia < 0 or self.so_luong < 0:
            raise ValueError("Giá và số lượng không được âm.")


def tim_kiem(tu_khoa: str = "") -> list[dict]:
    with ket_noi() as conn:
        rows = conn.execute(
            """
            SELECT * FROM lich_ve_sinh
            WHERE (? = '' OR ten LIKE '%' || ? || '%')
            ORDER BY ngay_tao DESC
            """,
            (tu_khoa.strip(), tu_khoa.strip()),
        ).fetchall()
    return [dict(row) for row in rows]


def them(du_lieu: LichVeSinh) -> int:
    du_lieu.kiem_tra()
    with ket_noi() as conn:
        cur = conn.execute(
            """
            INSERT INTO lich_ve_sinh (ten, mo_ta, gia, so_luong, trang_thai)
            VALUES (?, ?, ?, ?, ?)
            """,
            (du_lieu.ten, du_lieu.mo_ta, du_lieu.gia,
             du_lieu.so_luong, int(du_lieu.trang_thai)),
        )
        return int(cur.lastrowid)


def cap_nhat(id_: int, du_lieu: LichVeSinh) -> None:
    du_lieu.kiem_tra()
    with ket_noi() as conn:
        conn.execute(
            """
            UPDATE lich_ve_sinh
            SET ten = ?, mo_ta = ?, gia = ?, so_luong = ?, trang_thai = ?
            WHERE id = ?
            """,
            (chuan_hoa_ten(du_lieu), du_lieu.mo_ta, du_lieu.gia,
             du_lieu.so_luong, int(du_lieu.trang_thai), id_),
        )


def chuan_hoa_ten(du_lieu: LichVeSinh) -> str:
    return du_lieu.ten.strip()


def xoa(id_: int) -> None:
    with ket_noi() as conn:
        conn.execute("DELETE FROM lich_ve_sinh WHERE id = ?", (id_,))
