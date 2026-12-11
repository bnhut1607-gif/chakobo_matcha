"""
Script nhập dữ liệu mẫu cho Cha Kobo
Chạy: python seed_data.py
"""
import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'chakobo_matcha.settings')
django.setup()

from about.models import AboutSection, CoreValue, BrandStory, BrandStoryPoint
from menu.models import MenuCategory, MenuItem
from product.models import ProductCategory, Product
from news.models import NewsCategory, News
from policy.models import PolicyPage

print("🌱 Bắt đầu nhập dữ liệu mẫu...")

# ── ABOUT ──────────────────────────────────────────────
AboutSection.objects.all().delete()
AboutSection.objects.create(
    title="Không gian matcha cao cấp mang hồn Nhật Bản",
    desc_1="Cha Kobo ra đời từ niềm đam mê thuần túy với matcha truyền thống Nhật Bản. Chúng tôi mang đến không gian thưởng trà tinh tế, nơi mỗi ly matcha là một hành trình khám phá hương vị và tâm hồn.",
    desc_2="Từng lá trà được tuyển chọn kỹ lưỡng từ các vùng trồng trà nổi tiếng tại Nhật Bản như Uji, Nishio và Kagoshima, đảm bảo chất lượng cao nhất trong từng sản phẩm.",
    desc_3="Không gian tại Cha Kobo được thiết kế theo phong cách tối giản Nhật Bản, tạo nên bầu không khí yên tĩnh và thư thái, lý tưởng để thư giãn và tận hưởng.",
)
print("  ✅ About section")

CoreValue.objects.all().delete()
for icon, title, desc in [
    ("leaf", "Chất lượng", "Matcha nguyên chất 100% từ Nhật Bản, không phẩm màu, không chất bảo quản."),
    ("heart", "Tâm huyết", "Mỗi ly trà được pha chế thủ công với sự tận tâm và tình yêu với nghề."),
    ("spa", "Không gian", "Thiết kế tối giản Nhật Bản, mang lại trải nghiệm thư giãn và bình yên."),
    ("certificate", "Bền vững", "Cam kết sử dụng nguồn nguyên liệu bền vững và thân thiện với môi trường."),
    ("users", "Cộng đồng", "Kết nối những người yêu trà, chia sẻ văn hóa thưởng trà Nhật Bản tại Việt Nam."),
    ("globe", "Xuất xứ", "Hợp tác trực tiếp với các nông trại trà uy tín tại Uji, Kyoto, Nhật Bản."),
]:
    CoreValue.objects.create(icon=icon, title=title, description=desc)
print("  ✅ Core values (6)")

# ── MENU ──────────────────────────────────────────────
MenuCategory.objects.all().delete()
MenuItem.objects.all().delete()
cat_matcha = MenuCategory.objects.create(name="Matcha Drinks", order=1)
cat_coffee  = MenuCategory.objects.create(name="Coffee & Tea", order=2)
cat_food    = MenuCategory.objects.create(name="Đồ ăn nhẹ", order=3)
for cat, name, desc, price, featured in [
    (cat_matcha, "Matcha Latte", "Matcha Uji hảo hạng kết hợp sữa tươi nguyên kem, tạo nên hương vị béo ngậy và thơm mát.", 65000, True),
    (cat_matcha, "Matcha Espresso", "Sự kết hợp độc đáo giữa matcha và espresso đậm đà, dành cho người yêu cà phê và trà.", 75000, True),
    (cat_matcha, "Hojicha Latte", "Trà hojicha rang thơm kết hợp sữa tươi, mang hương vị ấm áp và thanh thoát.", 65000, True),
    (cat_matcha, "Matcha Smoothie", "Matcha xay lạnh cùng sữa tươi và đá bào, thức uống hoàn hảo cho ngày hè.", 70000, False),
    (cat_matcha, "Ceremonial Matcha", "Matcha cấp độ lễ nghi pha theo phong cách truyền thống Nhật Bản bằng chawan và chasen.", 90000, True),
    (cat_coffee, "Drip Coffee", "Cà phê nhỏ giọt từ hạt Arabica chọn lọc, hương thơm tinh tế và vị đậm đà.", 55000, True),
    (cat_coffee, "Oolong Tea", "Trà oolong Đài Loan hảo hạng, vị thanh nhẹ với hậu vị ngọt tự nhiên.", 50000, True),
    (cat_food, "Matcha Financier", "Bánh financier matcha mềm xốp, thơm mùi bơ và vị trà đặc trưng.", 45000, True),
    (cat_food, "Bánh Dorayaki Matcha", "Bánh dorayaki truyền thống Nhật Bản nhân matcha và đậu đỏ.", 55000, True),
    (cat_food, "Matcha Tiramisu", "Tiramisu phiên bản matcha, lớp kem mascarpone béo ngậy hòa quyện vị trà.", 75000, True),
]:
    MenuItem.objects.create(category=cat, name=name, description=desc, price=price, is_featured=featured)
print("  ✅ Menu (10 món)")

# ── PRODUCTS (với đầy đủ thông tin chi tiết) ──────────
ProductCategory.objects.all().delete()
Product.objects.all().delete()
pcat1 = ProductCategory.objects.create(name="Matcha Powder")
pcat2 = ProductCategory.objects.create(name="Tea Accessories")
pcat3 = ProductCategory.objects.create(name="Gift Sets")

products_data = [
    {
        "category": pcat1,
        "title": "Matcha Ceremonial Grade – Uji, Kyoto 30g",
        "slug": "matcha-ceremonial-grade-uji-kyoto-30g",
        "description": "Matcha cấp độ lễ nghi từ vùng Uji danh tiếng, Kyoto. Màu xanh rực rỡ, hương thơm tinh tế, thích hợp pha trà truyền thống.",
        "detail": "Matcha Ceremonial Grade là loại matcha cao cấp nhất, được làm từ lá trà non đầu vụ hái vào mùa xuân (Shincha). Trước khi thu hoạch 3 tuần, cây trà được che phủ hoàn toàn để tăng hàm lượng chlorophyll và L-theanine, tạo nên màu xanh đặc trưng và vị umami sâu sắc.\n\nSản phẩm phù hợp nhất để pha trà thuần theo phong cách truyền thống Nhật Bản (usucha hoặc koicha) bằng chawan và chasen. Ngoài ra cũng hoàn toàn phù hợp để pha matcha latte cao cấp.",
        "usage": "Cách pha trà truyền thống (Usucha):\n1. Rây 1.5g matcha (1 muỗng chavan) qua rây mịn vào chawan\n2. Thêm 70ml nước nóng 70-80°C (không dùng nước sôi)\n3. Đánh chasen theo hình chữ W hoặc M nhanh và đều trong 15-20 giây\n4. Thưởng thức ngay khi còn ấm\n\nCách pha Matcha Latte:\n1. Hòa tan 2g matcha với 30ml nước ấm thành paste\n2. Thêm 150ml sữa nóng hoặc lạnh tùy sở thích\n3. Khuấy đều và thưởng thức",
        "ingredients": "Thành phần: 100% lá trà xanh Camellia sinensis\nXuất xứ: Vùng Uji, tỉnh Kyoto, Nhật Bản\nKhông chứa: Phẩm màu, chất bảo quản, đường, gluten\nCertified Organic theo tiêu chuẩn JAS Nhật Bản",
        "weight": "30g / hộp",
        "origin": "Uji, Kyoto – Nhật Bản",
        "price": 280000,
        "price_original": 350000,
        "is_featured": True,
    },
    {
        "category": pcat1,
        "title": "Matcha Culinary Grade – Nishio 100g",
        "slug": "matcha-culinary-grade-nishio-100g",
        "description": "Matcha nấu ăn chất lượng cao từ vùng Nishio, phù hợp làm bánh, smoothie và các món tráng miệng.",
        "detail": "Matcha Culinary Grade từ Nishio – thủ phủ sản xuất matcha lớn nhất Nhật Bản, chiếm hơn 60% sản lượng matcha toàn quốc. Đây là loại matcha lý tưởng cho việc nấu ăn và pha chế do có vị đậm hơn, chịu nhiệt tốt và giá thành hợp lý hơn ceremonial grade.\n\nSản phẩm giữ được hương vị và màu sắc xanh đẹp ngay cả khi kết hợp với các nguyên liệu khác như bơ, sữa, trứng trong bánh ngọt.",
        "usage": "Ứng dụng phổ biến:\n- Bánh matcha: thêm 1-2 thìa cà phê vào công thức bánh\n- Matcha smoothie: 1 thìa cà phê + sữa + trái cây\n- Matcha ice cream: hòa với kem nền\n- Matcha latte: 2g + 30ml nước ấm + sữa\n- Matcha granola, yogurt, overnight oats",
        "ingredients": "Thành phần: 100% lá trà xanh Camellia sinensis\nXuất xứ: Vùng Nishio, tỉnh Aichi, Nhật Bản\nKhông chứa: Phẩm màu, chất bảo quản, đường",
        "weight": "100g / túi zip",
        "origin": "Nishio, Aichi – Nhật Bản",
        "price": 180000,
        "price_original": None,
        "is_featured": True,
    },
    {
        "category": pcat1,
        "title": "Hojicha Powder – Trà Rang Thơm 50g",
        "slug": "hojicha-powder-tra-rang-thom-50g",
        "description": "Bột hojicha rang thơm, màu nâu đỏ đặc trưng, hương caramel nhẹ nhàng, ít caffeine.",
        "detail": "Hojicha là loại trà xanh Nhật Bản được rang ở nhiệt độ cao (khoảng 200°C), tạo nên màu nâu đỏ đặc trưng và hương thơm caramel ấm áp. Quá trình rang giúp giảm đáng kể hàm lượng caffeine, khiến hojicha trở thành lựa chọn tuyệt vời cho buổi tối hoặc những ai nhạy cảm với caffeine.\n\nBột hojicha mịn của Cha Kobo được nghiền từ lá hojicha chất lượng cao, giữ nguyên hương thơm rang đặc trưng.",
        "usage": "Cách pha Hojicha Latte:\n1. Hòa 2g bột hojicha với 30ml nước nóng 90°C\n2. Khuấy đều cho tan hoàn toàn\n3. Thêm 150ml sữa nóng, khuấy đều\n4. Có thể thêm mật ong hoặc đường theo khẩu vị\n\nCũng dùng được như matcha trong bánh và các món tráng miệng.",
        "ingredients": "Thành phần: 100% lá trà hojicha rang\nXuất xứ: Tỉnh Kyoto, Nhật Bản\nKhông chứa: Phẩm màu, chất bảo quản, đường",
        "weight": "50g / hộp",
        "origin": "Kyoto – Nhật Bản",
        "price": 150000,
        "price_original": None,
        "is_featured": False,
    },
    {
        "category": pcat2,
        "title": "Chasen – Chổi Đánh Matcha 80 Răng",
        "slug": "chasen-choi-danh-matcha-80-rang",
        "description": "Chổi đánh matcha làm thủ công từ tre, 80 răng mảnh, đạt chuẩn truyền thống Nhật Bản.",
        "detail": "Chasen (茶筅) là dụng cụ không thể thiếu trong nghệ thuật pha trà matcha. Mỗi chiếc chasen của Cha Kobo được làm thủ công bởi các nghệ nhân tại làng Takayama, Nara – nơi sản xuất chasen lâu đời nhất Nhật Bản với hơn 500 năm lịch sử.\n\nModel 80 răng (Kazuho) phù hợp cho cả usucha (trà loãng) và koicha (trà đặc), là lựa chọn đa năng nhất cho người mới bắt đầu và người dùng chuyên nghiệp.",
        "usage": "Hướng dẫn sử dụng và bảo quản:\n1. Trước khi dùng: ngâm đầu chasen vào nước ấm 1-2 phút để làm mềm các răng\n2. Khi đánh: dùng cổ tay đánh nhanh theo hình W hoặc M, không đánh theo hình tròn\n3. Sau khi dùng: rửa nhẹ dưới vòi nước lạnh, không dùng xà phòng\n4. Bảo quản: đặt trên kusenaoshi (giá đỡ chasen) để giữ hình dạng các răng\n5. Thay mới sau 2-3 tháng sử dụng thường xuyên",
        "ingredients": "Chất liệu: Tre vàng (Madake) – Phyllostachys bambusoides\nSản xuất tại: Làng Takayama, tỉnh Nara, Nhật Bản\nSố răng: 80 (Kazuho)\nKhông chứa chất tẩy màu hay hóa chất",
        "weight": "1 chiếc / hộp",
        "origin": "Takayama, Nara – Nhật Bản",
        "price": 220000,
        "price_original": None,
        "is_featured": True,
    },
    {
        "category": pcat2,
        "title": "Chawan – Bát Matcha Gốm Thủ Công",
        "slug": "chawan-bat-matcha-gom-thu-cong",
        "description": "Bát gốm thủ công phong cách Nhật, dung tích 350ml, lý tưởng để pha và thưởng trà matcha.",
        "detail": "Chawan (茶碗) là bát trà trung tâm của nghệ thuật trà đạo Nhật Bản. Chiếc chawan này được làm thủ công bởi các nghệ nhân gốm, mỗi chiếc có hoa văn và màu sắc độc đáo riêng – không có hai chiếc nào giống nhau hoàn toàn.\n\nPhong cách Wabi-sabi (không hoàn hảo là vẻ đẹp): bề mặt gốm cố ý để lại các vân tự nhiên, vết màu không đều và cấu trúc thô sơ tinh tế, thể hiện triết học thẩm mỹ Nhật Bản.",
        "usage": "Hướng dẫn sử dụng:\n1. Lần đầu sử dụng: rửa bằng nước ấm, không dùng xà phòng mạnh\n2. Trước khi pha trà: làm ấm chawan bằng cách đổ nước nóng vào rồi đổ ra\n3. Sau khi dùng: rửa nhẹ bằng nước ấm và miếng bọt biển mềm\n4. Để khô tự nhiên, không để trong máy rửa chén\n5. Tránh thay đổi nhiệt độ đột ngột để không nứt gốm",
        "ingredients": "Chất liệu: Đất sét cao lanh nung ở 1280°C\nMen: Men tự nhiên không chứa chì\nDung tích: 350ml\nSản xuất: Thủ công, mỗi chiếc là độc bản",
        "weight": "350ml / 280g",
        "origin": "Shigaraki, Shiga – Nhật Bản",
        "price": 320000,
        "price_original": 420000,
        "is_featured": True,
    },
    {
        "category": pcat3,
        "title": "Gift Set Starter Matcha – Trọn Bộ Nhập Môn",
        "slug": "gift-set-starter-matcha-tron-bo-nhap-mon",
        "description": "Bộ quà tặng hoàn hảo gồm: Matcha Ceremonial 30g + Chasen + Chawan + túi vải cao cấp.",
        "detail": "Gift Set Starter Matcha là bộ quà tặng được thiết kế dành cho những ai muốn bắt đầu hành trình khám phá thế giới matcha hoặc tặng người thân yêu một trải nghiệm ý nghĩa.\n\nBộ quà được đóng gói trong hộp cứng cao cấp có in logo Cha Kobo, kèm theo sách nhỏ hướng dẫn pha trà matcha bằng tiếng Việt và tiếng Anh.\n\nNội dung bộ quà:\n• Matcha Ceremonial Grade Uji 30g\n• Chasen thủ công 80 răng\n• Chawan gốm thủ công 350ml\n• Túi vải canvas Cha Kobo\n• Booklet hướng dẫn pha trà (song ngữ)\n• Thiệp chúc mừng (viết tay theo yêu cầu)",
        "usage": "Xem hướng dẫn chi tiết trong booklet đi kèm hoặc trên website Cha Kobo.\n\nGói quà có thể được cá nhân hóa với thiệp viết tay và ribbon màu theo yêu cầu. Liên hệ trực tiếp để được hỗ trợ.",
        "ingredients": "Bộ sản phẩm gồm:\n- Matcha Ceremonial Grade 30g (Uji, Kyoto)\n- Chasen tre thủ công 80 răng (Nara)\n- Chawan gốm thủ công 350ml\n- Túi canvas 100% cotton\n- Booklet hướng dẫn song ngữ",
        "weight": "Bộ quà / hộp cứng",
        "origin": "Nhật Bản & Việt Nam",
        "price": 750000,
        "price_original": 920000,
        "is_featured": True,
    },
]

for data in products_data:
    Product.objects.create(**data)
print(f"  ✅ Products ({len(products_data)} sản phẩm với đầy đủ chi tiết)")

# ── BRAND STORY ────────────────────────────────────────
BrandStory.objects.all().delete()
story = BrandStory.objects.create(
    label="Hành trình của chúng tôi",
    title="Từ tình yêu với matcha đến không gian trà đặc biệt",
    badge_number="5+", badge_label="Năm tâm huyết",
    intro_text="Cha Kobo bắt đầu từ một chuyến du lịch đến Kyoto năm 2019, nơi người sáng lập lần đầu tiên trải nghiệm nghi lễ pha trà matcha truyền thống. Bị cuốn hút bởi sự tinh tế và chiều sâu văn hóa ẩn chứa trong từng ly trà, ông đã quyết tâm mang tinh hoa ấy về Việt Nam.",
    closing_quote="Mỗi ly matcha không chỉ là một thức uống, mà là một khoảnh khắc dừng lại giữa cuộc sống bận rộn để tìm về sự bình yên trong tâm hồn.",
    brand_name="Cha Kobo", brand_tagline="Premium Matcha & Concept Space 🍵", is_active=True,
)
for i, (icon, content) in enumerate([
    ("leaf", "Tuyển chọn trực tiếp nguyên liệu từ các nông trại trà uy tín tại Uji và Nishio, Nhật Bản."),
    ("hand-holding-heart", "Đào tạo barista chuyên sâu về văn hóa trà đạo và kỹ thuật pha chế matcha truyền thống."),
    ("spa", "Thiết kế không gian theo triết học wabi-sabi, tôn vinh vẻ đẹp của sự đơn giản và chân thực."),
    ("seedling", "Cam kết phát triển bền vững, sử dụng bao bì thân thiện môi trường và giảm thiểu rác thải."),
]):
    BrandStoryPoint.objects.create(brand_story=story, icon=icon, content=content, order=i)
print("  ✅ Brand Story")

# ── NEWS ──────────────────────────────────────────────
NewsCategory.objects.all().delete()
News.objects.all().delete()
ncat1 = NewsCategory.objects.create(title="Tin tức")
ncat2 = NewsCategory.objects.create(title="Văn hóa trà")
ncat3 = NewsCategory.objects.create(title="Sản phẩm mới")
for cat, title, c1, c2 in [
    (ncat2, "Matcha và nghệ thuật trà đạo Nhật Bản",
     "Trà đạo (Chado) là một trong những nghệ thuật truyền thống tinh tế nhất của Nhật Bản. Không chỉ đơn thuần là uống trà, Chado còn là một triết lý sống, một con đường tìm kiếm sự hòa hợp giữa con người và thiên nhiên.",
     "Tại Cha Kobo, chúng tôi không chỉ phục vụ matcha như một thức uống thông thường. Mỗi ly trà được pha chế với sự tập trung và tôn trọng, theo đúng tinh thần ichi-go ichi-e – mỗi khoảnh khắc chỉ xảy ra một lần."),
    (ncat3, "Ra mắt dòng Matcha Ceremonial Grade mới",
     "Chúng tôi vui mừng giới thiệu dòng sản phẩm Matcha Ceremonial Grade mới nhất, được thu hoạch vào mùa xuân 2025 từ vùng Uji, Kyoto – vùng đất trồng matcha lâu đời và nổi tiếng nhất Nhật Bản.",
     "Matcha xuân (Shincha) được hái từ những lá trà non đầu mùa, sau 3 tuần che phủ để tăng hàm lượng L-theanine và chlorophyll. Kết quả là màu xanh rực rỡ, hương thơm tinh tế và vị ngọt dịu hiếm có."),
    (ncat1, "Cha Kobo mở rộng không gian tại tầng 2",
     "Đáp lại sự đón nhận nồng nhiệt của khách hàng, Cha Kobo chính thức khai trương không gian tầng 2 với sức chứa thêm 30 chỗ ngồi.",
     "Không gian mới được thiết kế theo phong cách tatami truyền thống, với ánh sáng tự nhiên và cây xanh, tạo cảm giác như đang thưởng trà giữa khu vườn Nhật Bản."),
]:
    News.objects.create(category=cat, title=title, content_1=c1, content_2=c2)
print("  ✅ News (3 bài)")

# ── POLICY ────────────────────────────────────────────
PolicyPage.objects.all().delete()
for page_type, title, content in [
    ("service", "Điều khoản dịch vụ", "Khi sử dụng dịch vụ của Cha Kobo, bạn đồng ý tuân thủ các điều khoản sau đây.\n\n1. Đặt bàn và hủy đặt bàn phải được thông báo trước ít nhất 2 giờ.\n2. Cha Kobo có quyền từ chối phục vụ trong trường hợp khách hàng vi phạm nội quy.\n3. Mang thức ăn và đồ uống từ bên ngoài vào không gian Cha Kobo là không được phép."),
    ("privacy", "Chính sách bảo mật", "Cha Kobo cam kết bảo vệ thông tin cá nhân của khách hàng.\n\n1. Thông tin cá nhân chỉ được sử dụng để cải thiện trải nghiệm dịch vụ.\n2. Chúng tôi không chia sẻ thông tin với bên thứ ba vì mục đích thương mại.\n3. Khách hàng có quyền yêu cầu xóa thông tin cá nhân bất kỳ lúc nào."),
    ("refund", "Chính sách hoàn trả", "Cha Kobo chấp nhận hoàn trả sản phẩm trong các trường hợp sau:\n\n1. Sản phẩm bị lỗi hoặc hư hỏng trong quá trình vận chuyển.\n2. Sản phẩm không đúng với mô tả.\n3. Yêu cầu hoàn trả phải được gửi trong vòng 7 ngày kể từ ngày nhận hàng."),
    ("payment", "Chính sách thanh toán", "Cha Kobo chấp nhận các hình thức thanh toán:\n\n1. Tiền mặt tại quán.\n2. Chuyển khoản ngân hàng.\n3. Ví điện tử: MoMo, ZaloPay, VNPay."),
]:
    PolicyPage.objects.create(page_type=page_type, title=title, content=content)
print("  ✅ Policies (4 trang)")

print("\n✅ XONG! Truy cập http://127.0.0.1:8000 để xem kết quả!")
