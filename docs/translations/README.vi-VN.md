# Syag — Bắt đầu nhanh

Syag chuyển mã nguồn và tài liệu cục bộ thành đồ thị tri thức có thể tìm kiếm cho nhà phát triển và trợ lý lập trình.

## Cài đặt

Cài Git và uv. Gói chưa được phát hành trên PyPI; hãy dùng nguồn chính thức.

~~~sh
uv tool install --python 3.12 "syag[mcp,ollama,watch,pdf,office,svg,sql] @ git+https://github.com/TheHalfMoon/Syag.git@main"
syag --help
~~~

## Phân tích cục bộ

Trong thư mục dự án, đặt backend thành none. Phân tích mã không cần mô hình hay API trả phí.

Bash / Zsh:

~~~sh
export SYAG_BACKEND=none
syag extract . --code-only --max-workers 1
syag cluster-only . --no-label
~~~

Windows PowerShell:

~~~powershell
$env:SYAG_BACKEND = 'none'
syag extract . --code-only --max-workers 1
syag cluster-only . --no-label
~~~

syag-out/graph.html

~~~sh
syag tree
syag export callflow-html
~~~

## Tìm kiếm và tích hợp

Thay tên hàm bằng tên trong dự án và chỉ chọn tích hợp cần thiết. Kiểm tra kết quả.

~~~sh
syag query "authentication"
syag path "login" "validate_token"
syag install --project --platform codex
~~~

## Thông tin thêm

Có thể cấu hình Ollama cục bộ cho tài liệu. Hướng dẫn đầy đủ bao gồm MCP, xuất dữ liệu, cập nhật và quyền riêng tư. Trang web và dịch vụ lưu trữ chưa được bao gồm.

- [English user guide](../USER_GUIDE.md)
- [Architecture](../../ARCHITECTURE.md)
- [Qualification](../qualification/product-completion.md)
