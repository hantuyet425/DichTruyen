# DichTruyen

Công cụ dịch truyện Trung–Việt, định hướng phát triển thêm biên tập bản convert theo hồ sơ V7/Piper.

## Trạng thái hiện tại

- Bản nhập ban đầu của script `dich.py`, dùng `Helsinki-NLP/opus-mt-zh-vi` thông qua Transformers/Marian.
- Đọc `truyen_trung.txt`, dịch lần lượt từng dòng và ghi `truyen_viet.txt`.
- Chưa huấn luyện thêm, chưa có trọng số riêng và chưa đo chất lượng tương đương ChatGPT.
- Quy tắc trong `docs/rules_v7_piper.txt` là yêu cầu biên tập cho giai đoạn tiếp theo. Script Marian hiện tại chưa thực thi các quy tắc đó và chưa có chế độ viết lại tiếng Việt.
- Chưa cấu hình GitHub Actions chạy dịch, ứng dụng web hoặc API. Đưa mã lên GitHub không tự chạy model trên máy chủ.

## Chạy trên máy tính

Dùng Python 3.11 hoặc 3.12, cài các thư viện:

```sh
python -m pip install -r requirements.txt
```

Đặt bản tiếng Trung UTF-8 tại `truyen_trung.txt` trong thư mục dự án, rồi chạy từ thư mục đó:

```sh
python dich.py
```

Trên Windows có thể mở `BAM_DE_DICH.bat` sau khi cài thư viện. Python phải có trong PATH. Lần đầu chạy cần Internet để tải model; không đóng terminal khi đang xử lý. Kết quả nằm ở `truyen_viet.txt`; script hiện tại ghi đè tệp này mỗi lần chạy.

## Giới hạn của bản ban đầu

- Mỗi dòng bị giới hạn đầu vào 512 token. Dòng dài có thể mất phần cuối vì script đang bật truncation.
- Chưa chia chương, xử lý ngữ cảnh dài, thống nhất tên bằng bảng khóa, lưu tiến độ hay chạy tiếp khi bị gián đoạn.
- Có lệnh chờ Enter nên cần chỉnh trước khi đưa vào tác vụ tự động.
- Chất lượng dịch cần người biên tập kiểm tra; sửa văn phong không tự khôi phục thông tin đã mất hoặc bị dịch sai trong bản convert.

## Hướng phát triển

1. Tách đoạn theo giới hạn token, giữ thứ tự, lưu tiến độ và kiểm tra thiếu đoạn.
2. Hai tác vụ chuyên biệt: dịch Trung–Việt; biên tập convert có đối chiếu nguồn Trung khi có.
3. Áp dụng tên Hán–Việt, phiên âm thuận đọc Piper, xưng hô, số liệu và định dạng V7 nhất quán.
4. Đánh giá trên các chương độc lập trước khi quyết định fine-tune và chọn môi trường GPU.

Đây là công cụ văn bản chuyên về dịch/biên tập; không có chức năng tạo ảnh hoặc trò chuyện nhân vật.

## Dữ liệu và model

Kho chỉ chứa mã và tài liệu chung. Các tệp truyện, bản dịch, dữ liệu huấn luyện, model tải về, thông tin đăng nhập và khóa API không được đưa vào kho. Chỉ xử lý văn bản bạn có quyền sử dụng. Model nền có giấy phép và model card riêng: https://huggingface.co/Helsinki-NLP/opus-mt-zh-vi.
