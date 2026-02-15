class Student:
    def __init__(self, student_id, active=True, has_debt=False):
        self.student_id = student_id
        self.active = active
        self.has_debt = has_debt


class EnrollmentService:
    def __init__(self):
        self.enrolled = set()

    def enroll(self, student, seats_available):
        if not student.active:
            raise ValueError("Student is inactive")

        if student.has_debt:
            raise ValueError("Student has debt")

        if seats_available <= 0:
            raise ValueError("No seats available")

        if student.student_id in self.enrolled:
            raise ValueError("Student already enrolled")

        self.enrolled.add(student.student_id)
        return True
