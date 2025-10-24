# Odoo 17.0 Docker Setup

## Mô tả
Dự án này cung cấp một môi trường Docker hoàn chỉnh để chạy Odoo 17.0 với PostgreSQL.

## Cấu trúc thư mục
```
odoo-17.0/
├── docker-compose.yml    # Cấu hình Docker Compose
├── config.env           # File cấu hình môi trường
├── addons/              # Thư mục chứa các addon tùy chỉnh
└── README.md            # File hướng dẫn này
```

## Cài đặt và chạy

### 1. Khởi động các container
```bash
docker-compose up -d
```

### 2. Kiểm tra trạng thái
```bash
docker ps
```

### 3. Xem logs
```bash
# Logs PostgreSQL
docker logs postgres_qlvb_base

# Logs Odoo
docker logs odoo_qlvb_base
```

### 4. Truy cập Odoo
Mở trình duyệt và truy cập: http://localhost:8069
# Cài đặt xdg-utils
sudo apt update
sudo apt install -y xdg-utils

# Kiểm tra Docker
docker ps

# Mở Odoo
xdg-open http://localhost:8069
## Cấu hình

### Database
- **Host**: postgres_qlvb_base
- **Port**: 5432
- **Database**: postgres
- **Username**: odoo
- **Password**: odoo

### Odoo
- **Port**: 8069
- **Addons path**: ./addons (mapped to /mnt/extra-addons)

## Quản lý

### Dừng các container
```bash
docker-compose down
```

### Dừng và xóa volumes
```bash
docker-compose down -v
```

### Restart container
```bash
docker-compose restart
```

## Troubleshooting

### Container không khởi động
1. Kiểm tra logs: `docker logs <container_name>`
2. Kiểm tra port conflicts
3. Đảm bảo Docker đang chạy

### Lỗi database connection
1. Đảm bảo PostgreSQL container đã khởi động hoàn toàn
2. Kiểm tra network connectivity giữa các container

### Lỗi permissions
1. Đảm bảo Docker có quyền truy cập thư mục
2. Kiểm tra file permissions trên Windows

## Liên hệ
Nếu có vấn đề, vui lòng kiểm tra logs và tài liệu Docker Compose.