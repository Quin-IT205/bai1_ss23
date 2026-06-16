from utils.file_helper import create_log_dir
from core.geo_calculator import calculate_distance
from core.time_estimator import predict_eta
from datetime import datetime, timedelta

shipments = [
    {
        "id": "TRK-001",
        "from_lat": 21.0285,
        "from_lon": 105.8542,
        "to_lat": 10.8231,
        "to_lon": 106.6297,
        "depart": "2026-06-10 08:00:00",
        "deadline": "2026-06-11 12:00:00"
    },
    {
        "id": "TRK-002",
        "from_lat": 21.0285,
        "from_lon": 105.8542,
        "to_lat": 16.0544,
        "to_lon": 108.2022,
        "depart": "2026-06-10 09:30:00",
        "deadline": "2026-06-10 15:00:00"
    },
]

create_log_dir("logs")
print("""====== HỆ THỐNG ĐIỀU PHỐI RIKKEI LOGISTICS =======
[INFO] Khởi tạo hệ thống lưu trữ log hành trình... Thành công.
---------------------------------------------------------------------------""")
for s in shipments:
    distance = calculate_distance(
        s["from_lat"], s["from_lon"],
        s["to_lat"], s["to_lon"]
    )

    eta = predict_eta(s["depart"], distance)
    deadline = datetime.strptime(s["deadline"], "%Y-%m-%d %H:%M:%S")
    print(f"\n[CHUYẾN XE {s['id']}]")
    print(f"- Khoảng cách vận chuyển: {distance:.2f} km")
    print(f"- Thời gian khởi hành: {s['depart']}")
    print(f"- Dự kiến cập bến (ETA): {eta}")

    if eta <= deadline:
        print("- Trạng thái: 🟢 AN TOÀN (Kịp tiến độ trước deadline)")
    else:
        print(f"- Trạng thái: 🔴 CẢNH BÁO (Trễ hạn! Deadline yêu cầu lúc {deadline:%H:%M:%S})")
    
print('========================================================')


# 1. Vì sao from math import * là anti-pattern?
# Vì:
# Gây ô nhiễm namespace (namespace pollution): import toàn bộ hàm vào global scope -> dễ trùng tên biến/hàm.
# Khó đọc code: không biết hàm đến từ đâu (sin, sqrt…).
# Khó debug: khi lỗi xảy ra khó xác định nguồn gốc.
# Nguy cơ ghi đè hàm/biến: tên bị trùng có thể bị override.
# Cách import an toàn hơn:
# import math
# math.sqrt(25)

# 2. Tệp cần thiết để biến thư mục thành Package:
# Tệp đặc biệt: __init__.py
# Vai trò:
# Đánh dấu thư mục là một Python package
# Cho phép import module từ thư mục đó
# Có thể dùng để:
# Khởi tạo package
# Điều khiển những gì được export
# Rút gọn import

# 3. Cấu trúc cây thư mục sau khi tối ưu project
# project/
# |
# |---main.py
# │
# |---utils/
# │   |--- __init__.py
# │   |--- file_helper.py
# │
# |---core/
# │   |--- __init__.py
# │   |--- geo_calculator.py
# │   |--- time_estimator.py
# │
# |---logs/