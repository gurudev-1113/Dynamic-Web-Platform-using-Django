from faker import Faker
from .models import Students
import random

fake = Faker()

def fake_db() -> None:
    try:
        for i in range(22):
            name = fake.name()
            age = random.randint(20, 25)
            email = fake.email()
            mobile_num = random.randint(1000000000,9999999999)
            address = fake.address()

            Students.objects.create(
                name=name,
                age=age,
                email=email,
                mobile_num=mobile_num,
                address=address,
            )

        print("Fake data inserted successfully!")

    except Exception as e:
        print("Error:", e)
