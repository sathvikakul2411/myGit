
@field_validator("email")
@classmethod
def validate_email_domain(cls, value: EmailStr) -> EmailStr:
    valid_domains = {"hdfc.com", "icic.com"}
    domain = value.rsplit("@", 1)[-1].casefold()
    if domain not in valid_domains:
        raise ValueError("email must use hdfc.com or icic.com")
    return value