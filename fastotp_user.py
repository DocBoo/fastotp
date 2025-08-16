from pydantic import BaseModel
import random
import uuid

OTP_DIGITS = 6  # Number of digits in the OTP


"""
Generates a random number with d digits
"""
def getRandomDigits(d):
    return random.randint(int('1'+'0'*(d-1)), int('9'*d))


# Pydantic model for item data
class OTPUser(BaseModel):
    uuid4: str
    email: str
    OTP: str

    @classmethod
    def createOTPWithEmail(self, email: str):
        newUUID = str(uuid.uuid4())  # Generate a unique uuid
        newOTP = str(getRandomDigits(OTP_DIGITS))  # Generate a new OTP
        # Create a new OTPUser instance with the generated uuid and email
        user = OTPUser(uuid4=newUUID, email=email, OTP=newOTP)
        return user

    def json(self):
        return self.model_dump_json()

    def parse_raw(raw_data):
        return OTPUser.model_validate_json(raw_data)

    def __str__(self):
        return f"OTPUser(uuid4={self.uuid4}, email={self.email}, OTP={self.OTP})"
