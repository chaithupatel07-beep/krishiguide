import re
from typing import Optional, Any
from datetime import datetime
from pydantic import BaseModel, Field, EmailStr, ConfigDict, model_validator

VALID_LANGUAGES = {"English", "Telugu", "Hindi"}


def normalize_phone_digits(phone: Optional[str]) -> Optional[str]:
    if not phone or not phone.strip():
        return None
    digits = re.sub(r"\D", "", phone.strip())
    if len(digits) == 12 and digits.startswith("91"):
        digits = digits[2:]
    return digits or None


class UserRegisterRequest(BaseModel):
    full_name: str = Field(..., min_length=2, max_length=255, description="Full name of the user")
    email: EmailStr = Field(..., description="Valid unique email address")
    password: str = Field(..., min_length=8, max_length=128, description="Strong password (min 8 chars with letter and digit)")
    confirm_password: Optional[str] = Field(None, description="Password confirmation")
    phone_number: Optional[str] = Field(None, max_length=32, description="Farmer mobile number")
    state: Optional[str] = Field(None, max_length=120, description="State name")
    district: Optional[str] = Field(None, max_length=120, description="District name")
    village: Optional[str] = Field(None, max_length=120, description="Village name")
    preferred_language: Optional[str] = Field("English", description="Preferred language: English, Telugu, or Hindi")
    role: Optional[str] = Field("farmer", description="Default public role is farmer. Admins/Experts cannot self-register.")

    @model_validator(mode="after")
    def validate_registration_fields(self) -> "UserRegisterRequest":
        # Full name check
        if not self.full_name or len(self.full_name.strip()) < 2:
            raise ValueError("Full name must be at least 2 characters.")

        # Password strength check
        pwd = self.password or ""
        if len(pwd) < 8 or not re.search(r"[A-Za-z]", pwd) or not re.search(r"\d", pwd):
            raise ValueError("Password must be at least 8 characters long and include both a letter and a number.")

        # Confirm password check (when submitted)
        if self.confirm_password is not None and self.confirm_password != pwd:
            raise ValueError("Passwords do not match.")

        # Mobile number format validation (when provided)
        if self.phone_number is not None and self.phone_number.strip():
            raw = self.phone_number.strip()
            digits = re.sub(r"\D", "", raw)
            if len(digits) == 10:
                if not re.match(r"^[6-9]\d{9}$", digits):
                    raise ValueError("Enter a valid 10-digit Indian mobile number starting with 6-9.")
            elif len(digits) == 12 and digits.startswith("91"):
                if not re.match(r"^91[6-9]\d{9}$", digits):
                    raise ValueError("Enter a valid Indian mobile number with +91 prefix.")
            elif not (10 <= len(digits) <= 15):
                raise ValueError("Mobile number must contain between 10 and 15 digits.")

        # Preferred language normalization
        if self.preferred_language:
            lang_clean = self.preferred_language.strip().capitalize()
            if lang_clean not in VALID_LANGUAGES:
                raise ValueError("Preferred language must be English, Telugu, or Hindi.")
            self.preferred_language = lang_clean

        return self


class UserLoginRequest(BaseModel):
    email: EmailStr = Field(..., description="Registered user email")
    password: str = Field(..., min_length=1, description="Account password")


class UserResponse(BaseModel):
    id: int
    full_name: str
    email: str
    phone_number: Optional[str] = None
    role: str
    account_status: str
    created_at: datetime
    state: Optional[str] = None
    district: Optional[str] = None
    village: Optional[str] = None
    preferred_language: str = "English"
    farm_size: Optional[float] = None
    soil_type: Optional[str] = None
    access_token: Optional[str] = None
    token_type: str = "bearer"
    expires_in: Optional[int] = None

    model_config = ConfigDict(from_attributes=True)


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    expires_in: int  # in seconds
    user: UserResponse


class ApiResponse(BaseModel):
    success: bool = True
    message: str
    data: Optional[Any] = None
    timestamp: datetime = Field(default_factory=datetime.utcnow)
