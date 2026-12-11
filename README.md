# 🍵 Cha Kobo – Django Website

Website matcha cao cấp xây dựng bằng Django, thiết kế theo phong cách chakobotea.com

## Cấu trúc ứng dụng

```
chakobo_matcha/
├── main/           # Trang chủ + Hero Slides
├── about/          # Giới thiệu + Giá trị cốt lõi
├── menu/           # Thực đơn (categories + items)
├── product/        # Sản phẩm bán lẻ
├── brand_story/    # Câu chuyện thương hiệu
├── contact/        # Form liên hệ
├── news/           # Tin tức / Blog
├── policy/         # Các trang chính sách
└── static/         # CSS, JS
```

## Cài đặt & Chạy

```bash
# 1. Tạo và kích hoạt venv
python3 -m venv venv
source venv/bin/activate

# 2. Cài thư viện
pip install django pillow

# 3. Migrate database
python manage.py migrate

# 4. Tạo tài khoản admin
python manage.py createsuperuser

# 5. Chạy server
python manage.py runserver
```

Truy cập:
- Website: http://127.0.0.1:8000
- Admin:   http://127.0.0.1:8000/admin

## Tài khoản Admin mặc định
- Username: `admin`
- Password: `admin123`
⚠️ Đổi mật khẩu ngay sau khi đăng nhập!

## Hướng dẫn nhập liệu qua Admin

### 1. Trang chủ – Hero Slides
Admin → Main → Slides Hero → Thêm slide (ảnh nền, tiêu đề, nút CTA)

### 2. Giới thiệu
Admin → About → Giới thiệu → Nhập mô tả + 3 ảnh
Admin → About → Giá trị cốt lõi → Thêm icon + nội dung

### 3. Menu
Admin → Menu → Danh mục menu → Thêm (Matcha, Coffee, Food...)
Admin → Menu → Thực đơn → Thêm món + giá + ảnh

### 4. Sản phẩm
Admin → Product → Danh mục sản phẩm → Thêm
Admin → Product → Sản phẩm → Thêm (bật "Nổi bật" để hiện ở trang chủ)

### 5. Brand Story
Admin → Brand Story → Thêm story + các điểm nội dung inline

### 6. Tin tức
Admin → News → Loại tin tức → Thêm
Admin → News → Tin tức → Viết bài + ảnh

### 7. Chính sách
Admin → Policy → Thêm (chọn loại: service/privacy/payment/refund)

## URLs
| URL | Trang |
|-----|-------|
| / | Trang chủ |
| /about/ | Giới thiệu |
| /menu/ | Thực đơn |
| /products/ | Sản phẩm |
| /brand-story/ | Câu chuyện |
| /news/ | Tin tức |
| /contact/ | Liên hệ |
| /policy/privacy/ | Bảo mật |
| /policy/service/ | Điều khoản |
| /admin/ | Quản trị |
