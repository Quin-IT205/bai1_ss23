import os

def create_log_dir(dir_name):
    """
    Tạo thư mục nếu chưa tồn tại
    Tránh FileExistsError
    """
    if not os.path.exists(dir_name):
        os.makedirs(dir_name)