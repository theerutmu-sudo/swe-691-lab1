def calculate_grade(scores):
    # ตรวจสอบว่าลิสต์ว่างหรือไม่ เพื่อป้องกัน ZeroDivisionError
    if not scores:
        return "N/A", 0.0  # หรือส่งค่ากลับตามที่ระบบต้องการ เช่น None, 0

    # ใช้ sum() แทนการเขียน Loop เพื่อความกระชับและลดโอกาสเกิดข้อผิดพลาด
    total = sum(scores)
    average = total / len(scores)

    if average >= 80:
        grade = "A"
    elif average >= 70:
        grade = "B"
    elif average >= 60:
        grade = "C"
    elif average >= 50:
        grade = "D"
    else:
        grade = "F"

    return grade, average

# กรณีใช้งานทั่วไป
scores1 = [85, 92, 78, 88, 95]
print(f"Scores 1: {calculate_grade(scores1)}")

# กรณีที่ส่งลิสต์ว่างเข้ามา (จะไม่เกิด Error แล้ว)
scores2 = []
print(f"Scores 2 (Empty): {calculate_grade(scores2)}")
