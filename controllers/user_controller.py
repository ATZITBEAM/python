from config.database import supabase

def register_user(email: str, password: str):
    try:
        # Supabase returns an AuthResponse object
        response = supabase.auth.sign_up({"email": email, "password": password})
        
        # Check if the user object exists in the response
        if response.user:
            return {
                "status": 201,
                "message": "User registered successfully!",
                "data": response.user
            }
        else:
            return {
                "status": 400,
                "message": "Registration failed: No user data returned."
            }

    except Exception as e:
        print(f"Error registering user: {e}")
        # Customizing the error to show as a 500 error
        return {
            "status": 500,
            "message": f"Not registered: {str(e)}"
        }
def login_user(email: str, password: str):
    try:
        # Supabase returns an AuthResponse object
        response = supabase.auth.sign_in_with_otp({"email": email, "password": password})
        
        # Check if the user object exists in the response
        if response.user:
            return {
                "status": 200,
                "message": "User logged in successfully!",
                "data": response.user
            }
        else:
            return {
                "status": 400,
                "message": "Login failed: No user data returned."
            }

    except Exception as e:
        print(f"Error logging in user: {e}")
        # Customizing the error to show as a 500 error
        return {
            "status": 500,
            "message": f"Not logged in: {str(e)}"
        }
# Example usage:
# result = register_user("test@example.com", "securePassword123")
# print(result["message"])