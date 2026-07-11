def calculate_grade(scores):
    # 1. ตรวจสอบก่อนว่าลิสต์ว่างหรือไม่ เพื่อป้องกัน ZeroDivisionError
    if not scores:
        return "N/A", 0  # หรือจะ return None, 0 ตามความเหมาะสม

    # 2. ใช้ sum() แทนการเขียน loop เพื่อความรวดเร็วและอ่านง่าย
    total = sum(scores)
    average = total / len(scores)

    # 3. การเช็คเงื่อนไขตัดเกรด (คงเดิมเพราะตรรกะถูกต้องแล้ว)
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

# ทดสอบการใช้งาน
scores = [85, 92, 78, 88, 95]
grade, avg = calculate_grade(scores)
print(f"Grade: {grade}, Average: {avg:.2f}")

# ทดสอบกรณีลิสต์ว่าง (เพื่อดูว่า bug หายไปหรือยัง)
empty_scores = []
print(f"Empty Case: {calculate_grade(empty_scores)}")
