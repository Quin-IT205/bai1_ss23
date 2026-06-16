import math

def calculate_distance(lat1, lon1, lat2, lon2):
    """
    Tính khoảng cách gần đúng (km)
    """
    x = lat2 - lat1
    y = lon2 - lon1
    d = math.sqrt(x**2 + y**2)
    return d * 111