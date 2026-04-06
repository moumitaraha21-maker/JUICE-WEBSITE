import os
import shutil

src_mango = r"c:\Users\moumi\OneDrive\Desktop\juice\ezgif-121e06d4e34e9efb-jpg"
src_chocolate = r"c:\Users\moumi\OneDrive\Desktop\juice\ezgif-4403d518a19ec10f-jpg"
dst_mango = r"c:\Users\moumi\OneDrive\Desktop\juice\public\images\mango"
dst_chocolate = r"c:\Users\moumi\OneDrive\Desktop\juice\public\images\chocolate"

def copy_frames(src, dst):
    if not os.path.exists(dst):
        os.makedirs(dst)
    for i in range(1, 121):
        num = str(i).zfill(3)
        filename = f"ezgif-frame-{num}.jpg"
        src_path = os.path.join(src, filename)
        dst_path = os.path.join(dst, filename)
        if os.path.exists(src_path):
            shutil.copy2(src_path, dst_path)

copy_frames(src_mango, dst_mango)
copy_frames(src_chocolate, dst_chocolate)
print("Assets copied successfully")
