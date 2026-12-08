from time import sleep

from celery import shared_task
from django.conf import settings
from django.core.mail import send_mail


@shared_task
def add(x, y):
    print(f"Adding {x} + {y}")
    sleep(15)
    return x + y


@shared_task
def send_otp_mail(email, otp):
    send_mail(
        subject="OTP Verification",
        message=f"Your OTP is: {otp}",
        from_email=settings.EMAIL_HOST_USER,
        recipient_list=[email],
    )


@shared_task
def send_report_mail():
    send_mail(
        subject="Report",
        message="This is a test report.",
        from_email=settings.EMAIL_HOST_USER,
        recipient_list=[
            "riszav.01@gmail.com",
            "abdurauf7771@gmail.com",
        ],
    )
