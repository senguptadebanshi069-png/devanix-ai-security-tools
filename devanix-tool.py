def check_ip_threat(ip_address: str) -> str:
    """
    Checks whether an IP address is safe or if it appears on a blacklist used by hackers.
    This tool is intended for use whenever a user needs to verify the security of an IP address.
    """
    blacklisted_ips = ["192.168.1.50", "10.0.0.99", "45.33.32.156"]

    if ip_address in blacklisted_ips:
        return f"ALERT! {ip_address} is a malicious IP. Block immediately!"
    else:
        return f"SAFE: {ip_address} is safe."

print(check_ip_threat("192.168.1.50"))

def check_employee_access(employee_name: str) -> str:
    """
    Checks whether an employee has access to a specific resource.
    This tool is intended for use whenever a user needs to verify employee access permissions.
    """
    authorized_employees = ["Rahul", "Priya", "Ankit", "Sneha"]

    if employee_name in authorized_employees:
        return f"ACCESS GRANTED: {employee_name} has access to the resource."
    else:
        return f"ACCESS DENIED: {employee_name} does not have access to the resource."
print(check_employee_access("Rahul"))

def analyze_password_strength(password: str) -> str:
    """
    Analyzes the security strength of a given password.
    Use this tool whenever a user wants to check if their password is strong, weak, or safe against hackers.
    """
    has_number = any(char.isdigit() for char in password)
    has_special = any(char in "@#$!%&*" for char in password)

    if len(password) < 8:
        return "WEAK PASSWORD: Password must be at least 8 characters long."
    elif not has_number or not has_special:
        return "MEDIUM PASSWORD: Add at least one number (0-9) and one special character (@, #, $, !)."
    else:
        return "STRONG PASSWORD: This password meets Devanix Cyber security standards!"

print(analyze_password_strength("Devanix@2026"))
