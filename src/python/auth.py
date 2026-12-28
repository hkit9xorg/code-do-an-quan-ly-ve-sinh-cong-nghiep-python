# Code mẫu minh họa cấu trúc đồ án để tham khảo cách tổ chức thư mục, không phải source đầy đủ của sản phẩm. Bản đầy đủ kèm báo cáo Word, slide và hướng dẫn cài đặt xem tại https://hotrolaptrinh.github.io/

"""Đăng nhập minh họa: mật khẩu luôn lưu dạng băm, không lưu mật khẩu gốc."""
import hashlib
import hmac
import os


def bam_mat_khau(mat_khau: str, muoi: bytes | None = None) -> tuple[bytes, bytes]:
    muoi = muoi or os.urandom(16)
    khoa = hashlib.pbkdf2_hmac("sha256", mat_khau.encode(), muoi, 200_000)
    return muoi, khoa


def kiem_tra_mat_khau(mat_khau: str, muoi: bytes, khoa_da_luu: bytes) -> bool:
    _, khoa = bam_mat_khau(mat_khau, muoi)
    return hmac.compare_digest(khoa, khoa_da_luu)
