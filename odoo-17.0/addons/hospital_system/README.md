# 🏥 Hospital Management System

Hệ thống quản lý bệnh viện toàn diện được xây dựng trên Odoo 17.0 với giao diện hiện đại và đầy đủ chức năng CRUD.

## ✨ Tính năng chính

### 👥 Quản lý Bệnh nhân
- Thông tin cá nhân và lịch sử bệnh án
- Trạng thái điều trị (Nhập viện, Đang điều trị, Xuất viện, v.v.)
- Lịch sử khám bệnh và điều trị
- Xóa bệnh nhân với xác nhận

### 👨‍⚕️ Quản lý Bác sĩ
- Thông tin bác sĩ và chuyên khoa
- Số năm kinh nghiệm và phí khám
- Trạng thái hoạt động
- Lịch làm việc

### 📅 Lịch hẹn
- Đặt lịch khám bệnh
- Quản lý lịch trình bác sĩ
- Thông báo và nhắc nhở

### 💊 Quản lý Thuốc & Dịch vụ
- Danh mục thuốc với giá và đơn vị
- Dịch vụ y tế và chi phí
- Quản lý kho thuốc

### 🏥 Phẫu thuật & Thủ thuật
- Lịch phẫu thuật
- Quản lý phòng mổ
- Trạng thái phẫu thuật

## 🎨 Giao diện

- **Thiết kế hiện đại** với Bootstrap 5
- **CSS tách riêng** dễ tùy chỉnh
- **Responsive** trên mọi thiết bị
- **Gradient buttons** và animations
- **Color-coded status** badges

## 🚀 Cài đặt

### Yêu cầu hệ thống
- Odoo 17.0
- PostgreSQL 14+
- Python 3.8+

### Cài đặt với Docker
```bash
# Clone repository
git clone <repository-url>
cd odoo-17.0

# Khởi động với Docker Compose
docker-compose up -d

# Truy cập Odoo
http://localhost:8069
```

### Cài đặt thủ công
1. Copy module vào thư mục addons của Odoo
2. Restart Odoo server
3. Vào Apps > Update Apps List
4. Tìm "Hospital Management System" và cài đặt

## 📁 Cấu trúc dự án

```
hospital_system/
├── __init__.py
├── __manifest__.py
├── README.md
├── data/
│   └── sequence_data.xml
├── models/
│   ├── __init__.py
│   ├── patient.py
│   ├── doctor.py
│   ├── appointment.py
│   ├── medication.py
│   ├── medical_service.py
│   └── surgery.py
├── views/
│   ├── patient_views.xml
│   ├── doctor_views.xml
│   ├── appointment_views.xml
│   ├── medication_views.xml
│   ├── medical_service_views.xml
│   ├── surgery_views.xml
│   ├── patient_delete_wizard_views.xml
│   └── hospital_menu.xml
├── wizard/
│   ├── __init__.py
│   └── patient_delete_wizard.py
├── security/
│   └── ir.model.access.csv
└── static/
    ├── description/
    │   └── index.html
    └── src/
        └── css/
            ├── assets.xml
            └── hospital_custom.css
```

## 🔧 Cấu hình

### Database
- **Host**: postgres_qlvb_base
- **Port**: 5432
- **Database**: postgres
- **User**: odoo
- **Password**: odoo

### pgAdmin
- **URL**: http://localhost:5050
- **Email**: admin@admin.com
- **Password**: admin

## 📝 Sử dụng

1. **Truy cập Odoo**: http://localhost:8069
2. **Đăng nhập** với tài khoản admin
3. **Vào module Hospital** từ menu chính
4. **Quản lý dữ liệu** với giao diện thân thiện

## 🛠️ Phát triển

### Thêm model mới
1. Tạo file Python trong `models/`
2. Thêm view XML trong `views/`
3. Cập nhật `__init__.py` và `__manifest__.py`

### Tùy chỉnh CSS
- Chỉnh sửa `static/src/css/hospital_custom.css`
- Sử dụng classes có sẵn: `hospital-btn`, `hospital-table`, `hospital-form`

## 📄 License

LGPL-3

## 👨‍💻 Tác giả

**Duy Student**  
Website: https://hvpnvn.edu.vn

## 🤝 Đóng góp

Mọi đóng góp đều được chào đón! Vui lòng tạo issue hoặc pull request.

---

⭐ **Nếu thấy hữu ích, hãy star repository này!** ⭐