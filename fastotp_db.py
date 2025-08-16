# Import Redis client
import redis
from fastotp_user import OTPUser

# Initialize Redis connection
r = redis.Redis(host='localhost', port=6379, decode_responses=True)

OTP_TTL: int = 5 * 60  # Time to live for OTPs in seconds


def isOTP_ServerAlive():
    try:
        r.ping()
        return True
    except redis.ConnectionError:
        return False


def createOTP_ForEMail(email: str) -> OTPUser | None:
    try:
        newUser = OTPUser.createOTPWithEmail(email)
        # Serialize and store in Redis
        r.set(f"user:{newUser.uuid4}", newUser.json(), ex=OTP_TTL)
        return newUser
    except redis.ConnectionError:
        raise Exception("Could not connect to Redis server")


def getOTP_FromUUID(uuid4: str) -> OTPUser | None:
    try:
        # Retrieve and deserialize
        stored_user = r.get(f"user:{uuid4}")

        if not stored_user:
            return None

        # Get the OTP value for the email
        retrieved_user = OTPUser.parse_raw(stored_user)
        return retrieved_user

    except redis.ConnectionError:
        raise Exception("Could not connect to Redis server")


def getOTP_TTLFromUUID(uuid4: str) -> int:
    try:
        # Retrieve and deserialize
        ttlInSeconds = r.ttl(f"user:{uuid4}")

        if ttlInSeconds < 0:
            raise Exception("Invalid TTL value")

        # Get the OTP value for the email
        return ttlInSeconds

    except redis.ConnectionError:
        raise Exception("Could not connect to Redis server")
