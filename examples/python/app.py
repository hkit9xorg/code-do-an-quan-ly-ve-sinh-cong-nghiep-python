# Code mẫu minh họa cấu trúc đồ án để tham khảo cách tổ chức thư mục, không phải source đầy đủ của sản phẩm. Bản đầy đủ kèm báo cáo Word, slide và hướng dẫn cài đặt xem tại https://hotrolaptrinh.github.io/

"""Ứng dụng web minh họa bằng Flask cho đồ án quản lý lịch vệ sinh.

Chạy thử: pip install flask, rồi python app.py
"""
from flask import Flask, jsonify, redirect, render_template_string, request, url_for

from database import khoi_tao_bang
from models import LichVeSinh, them, tim_kiem, xoa

app = Flask(__name__)
khoi_tao_bang()

TRANG_DANH_SACH = """
<h1>Quản lý lịch vệ sinh</h1>
<form method="get">
  <input name="q" value="{{ q }}" placeholder="Tìm lịch vệ sinh...">
  <button type="submit">Tìm</button>
</form>
<table border="1" cellspacing="0" cellpadding="6">
  <tr><th>Tên</th><th>Giá</th><th>Số lượng</th></tr>
  {% for muc in danh_sach %}
  <tr><td>{{ muc['ten'] }}</td><td>{{ muc['gia'] }}</td>
      <td>{{ muc['so_luong'] }}</td></tr>
  {% endfor %}
</table>
"""


@app.get("/")
def trang_chu():
    return redirect(url_for("danh_sach"))


@app.get("/lich-ve-sinh")
def danh_sach():
    tu_khoa = request.args.get("q", "")
    return render_template_string(
        TRANG_DANH_SACH, danh_sach=tim_kiem(tu_khoa), q=tu_khoa
    )


@app.get("/api/lich-ve-sinh")
def api_danh_sach():
    return jsonify(tim_kiem(request.args.get("q", "")))


@app.post("/api/lich-ve-sinh")
def api_them():
    du_lieu = request.get_json(force=True)
    muc = LichVeSinh(
        ten=du_lieu.get("ten", ""),
        mo_ta=du_lieu.get("mo_ta", ""),
        gia=float(du_lieu.get("gia", 0)),
        so_luong=int(du_lieu.get("so_luong", 0)),
    )
    return jsonify({"id": them(muc)}), 201


@app.delete("/api/lich-ve-sinh/<int:id_>")
def api_xoa(id_: int):
    xoa(id_)
    return "", 204


if __name__ == "__main__":
    app.run(debug=True)
