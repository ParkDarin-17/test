import cv2
import pytesseract

# ระบุ path ของ Tesseract
pytesseract.pytesseract.tesseract_cmd = r"C:/Program Files/Tesseract-OCR/tesseract.exe"

# โหลดภาพ
image_filename = "image.jpg"
image = cv2.imread(image_filename)

# แปลงเป็นภาพขาวดำ (grayscale)
gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# ✅ เพิ่มความละเอียดของภาพ (เช่น 2 เท่า)
scale = 2
width = int(gray_image.shape[1] * scale)
height = int(gray_image.shape[0] * scale)
gray_image = cv2.resize(gray_image, (width, height), interpolation=cv2.INTER_CUBIC)

# ✅ ทำให้ภาพคมขึ้น (Sharpen)
sharpen_kernel = np.array([[-1,-1,-1], [-1,9,-1], [-1,-1,-1]])
gray_image = cv2.filter2D(gray_image, -1, sharpen_kernel)

# ✅ ใช้ Threshold เพื่อทำให้ตัวอักษรเด่นชัด
gray_image = cv2.threshold(gray_image, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)[1]

# อ่านข้อความจากภาพ
text = pytesseract.image_to_string(gray_image, lang='tha')
print(text)

# แสดงภาพ
cv2.imshow("Original Image", image)
cv2.imshow("Enhanced Image", gray_image)
cv2.waitKey(0)
cv2.destroyAllWindows()
