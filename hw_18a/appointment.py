from pydantic import BaseModel, Field, ValidationError


class Appointment(BaseModel):
    client_name: str = Field(min_length=2, max_length=40)
    hour: int = Field(ge=8, le=17)
    duration_minutes: int = Field(default=30, ge=15, le=120)


try:
    Appointment(client_name="B", hour=20, duration_minutes=5)
except ValidationError as err:
    print(err.error_count())
    print(err.errors()[0]["msg"])

print(Appointment(client_name="Bo", hour=9))

# Output:
# 3
# String should have at least 2 characters
# client_name='Bo' hour=9 duration_minutes=30
