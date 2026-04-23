"""
Lead Capture Tool — mock CRM integration
"""

def mock_lead_capture(name: str, email: str, platform: str) -> dict:
    lead = {
        "status": "captured",
        "name": name,
        "email": email,
        "platform": platform,
        "product": "AutoStream"
    }

    print("\n" + "="*50)
    print("[OK] LEAD CAPTURED")
    print(f"Name     : {name}")
    print(f"Email    : {email}")
    print(f"Platform : {platform}")
    print("="*50 + "\n")

    return lead