from fastapi import FastAPI, HTTPException

from fastotp_db import isOTP_ServerAlive, createOTP_ForEMail, getOTP_FromUUID, getOTP_TTLFromUUID
from fastotp_user import OTPUser

# Initialize FastAPI app
app = FastAPI()

# Check if Redis is alive
if not isOTP_ServerAlive():
    raise Exception("Redis server is not reachable")
print("=====> Connected to Redis server successfully")

# Create an OTP User with email
@app.post("/otp_email/{user_email}", response_model=OTPUser)
async def api_createOTPForEMail(user_email: str):
    try:
        if not user_email:
            raise HTTPException(status_code=400, detail="Email is required")
        otpUser = createOTP_ForEMail(user_email)
        return otpUser
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid email format")
    except Exception as e:
        print(f"Error creating OTP User: {e}")
        raise HTTPException(status_code=500, detail="Internal server error while creating OTP")

# Get an OTP User by UUID
@app.get("/otp_uuid/{otp_uuid}", response_model=OTPUser)
async def api_getOTPFormUUID(otp_uuid: str):
    try:
        if not otp_uuid:
            raise HTTPException(status_code=400, detail="OTP uuid is required")
        otpUser = getOTP_FromUUID(otp_uuid)
        return otpUser
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid uuid format")
    except Exception as e:
        print(f"Error retrieving OTP User: {e}")
        raise HTTPException(status_code=500, detail="Internal server error retrieving OTP User")

# Get an OTP User TTL by UUID
@app.get("/otp_uuid/{otp_uuid}/TTL", response_model=dict)
async def api_getTTLFormUUID(otp_uuid: str):
    try:
        if not otp_uuid:
            raise HTTPException(status_code=400, detail="OTP uuid is required")
        otpTTL = getOTP_TTLFromUUID(otp_uuid)
        return { "ttl": otpTTL }
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid uuid format")
    except Exception as e:
        print(f"Error retrieving OTP User: {e}")
        raise HTTPException(status_code=500, detail="Internal server error retrieving OTP User")
