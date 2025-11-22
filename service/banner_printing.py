
from service.constants import *

# def bannerPrinting():
#     with open(BANNERPATH) as f:
#         data = f.read()
#         print(data)
#         return None
    
def bannerPrinting(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        data = f.read()
        print(data)


def exit_banner_printing():
    with open(EXITBANNERPATH) as f:
        data = f.read()
        print(data)
        return None