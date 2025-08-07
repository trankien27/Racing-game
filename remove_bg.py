from PIL import Image

# Mở ảnh gốc
img1 = Image.open("assets/player1_car.png")
img2= Image.open("assets/player2_car.png")
# 📏 Resize lớn hơn
new_size = (70, 110)
resized1 = img1.resize(new_size)
resized2 = img2.resize(new_size)

# 💾 Ghi đè hoặc lưu ảnh mới
resized1.save("assets/player1_car.png")
resized2.save("assets/player2_car.png")

print("✅ player1_car.png đã xoay dọc và resize về", new_size)
