import pytest
from enrollment import Student, EnrollmentService
from payment import Invoice


# ---------- Enrollment Tests ----------

def test_successful_enrollment():
    service = EnrollmentService()
    student = Student("S1", active=True, has_debt=False)

    assert service.enroll(student, 5) == True


def test_inactive_student():
    service = EnrollmentService()
    student = Student("S2", active=False)

    with pytest.raises(ValueError):
        service.enroll(student, 5)


def test_student_with_debt():
    service = EnrollmentService()
    student = Student("S3", has_debt=True)

    with pytest.raises(ValueError):
        service.enroll(student, 5)


def test_no_seats_available():
    service = EnrollmentService()
    student = Student("S4")

    with pytest.raises(ValueError):
        service.enroll(student, 0)


def test_duplicate_enrollment():
    service = EnrollmentService()
    student = Student("S5")

    service.enroll(student, 5)

    with pytest.raises(ValueError):
        service.enroll(student, 5)


# ---------- Payment Tests ----------

def test_valid_payment():
    invoice = Invoice(100)
    invoice.apply_payment(50)

    assert invoice.balance == 50
    assert invoice.paid == False


def test_full_payment():
    invoice = Invoice(50)
    invoice.apply_payment(50)

    assert invoice.balance == 0
    assert invoice.paid == True


def test_payment_exceeds_balance():
    invoice = Invoice(100)

    with pytest.raises(ValueError):
        invoice.apply_payment(200)


def test_payment_zero_or_negative():
    invoice = Invoice(100)

    with pytest.raises(ValueError):
        invoice.apply_payment(0)

    with pytest.raises(ValueError):
        invoice.apply_payment(-10)
