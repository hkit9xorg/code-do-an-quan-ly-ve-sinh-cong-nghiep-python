# Code đồ án quản lý dịch vụ vệ sinh công nghiệp Python SQLite

Đồ án CNTT quản lý vệ sinh công nghiệp Python SQLite: hợp đồng, ca làm, phân công nhân viên, checklist nghiệm thu, vật tư sắp hết, kèm báo cáo Word và slide.

![Sơ đồ Use Case](https://hotrolaptrinh.github.io/img/w009-v2/preview-so-do-use-case.webp)

> Repo giới thiệu đề tài W009. Mã nguồn đầy đủ không công khai tại đây; xem ảnh giao diện, video demo, tài liệu và điều kiện bàn giao tại trang sản phẩm.

## Đề tài giải quyết gì?

Phần mềm hỗ trợ vận hành nghiệp vụ chính trên một giao diện web, có phân quyền, tìm kiếm, lọc, kiểm tra dữ liệu và báo cáo. Đã kiểm thử đầy đủ các chức năng chính, chương trình vận hành ổn định.

## Chức năng chính

- Tuyến việc theo ca và tiến độ checklist từng ca
- Hợp đồng theo khách hàng, địa điểm, chống trùng hợp đồng
- Phân công nhân viên, chống trùng giờ, checklist 1-20 mục
- Nghiệm thu có điều kiện khi đủ checklist
- Vật tư tồn kho, cảnh báo sắp hết và báo cáo

## Công nghệ

- Python 3.10+, SQLite, HTML/CSS/JavaScript
- Dữ liệu mẫu và hướng dẫn cài đặt nằm trong gói bàn giao.

## Chạy chương trình

Chạy `python3 app.py` (Windows: `py app.py`), mở `http://127.0.0.1:3102`.

Tài khoản theo vai trò được ghi trong hướng dẫn cài đặt kèm gói; khi triển khai cần đổi mật khẩu mặc định.

## Tài liệu kèm theo

Báo cáo Word 26 trang, slide 14 trang, 6 sơ đồ, 7 ảnh giao diện và dữ liệu mẫu.

## Xem demo và chi tiết

[W009 trên Hỗ Trợ Lập Trình](https://hotrolaptrinh.github.io/products/w009-quan-ly-dich-vu-ve-sinh-cong-nghiep/)

Từ khóa: code đồ án, đồ án CNTT, source code đồ án, báo cáo đồ án, code đồ án quản lý dịch vụ vệ sinh công nghiệp python sqlite.

## Code mẫu minh họa

Thư mục [`examples/`](examples/) chứa code mẫu Python minh họa cấu trúc một đồ án quản lý: model/entity, controller, service/repository, route và đăng nhập ở mức khung. Đây là code mẫu để tham khảo cách tổ chức thư mục và đặt tên, không phải source đầy đủ của sản phẩm. Bản đầy đủ kèm báo cáo Word, slide, sơ đồ và hướng dẫn cài đặt xem ở bảng sản phẩm phía trên hoặc tại [hotrolaptrinh.github.io](https://hotrolaptrinh.github.io/).
