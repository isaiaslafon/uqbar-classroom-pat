import logging
from .secrets import login_key

def logout():
    """Logout eliminando el token de memoria"""
    if login_key.is_logged_in():
        user_info = login_key.get_user_info()
        username = user_info['login'] if user_info else "unknown"
        
        confirm = input(f"Are you sure you want to logout '{username}'? (y/N): ").strip().lower()
        if confirm != 'y':
            print("Logout cancelled.")
            return
        
        login_key.delete()
        logging.info(f"✅ Logged out successfully (token removed from memory)")
        print(f"\n✅ Session ended for '{username}'. Token cleared from memory.")
    else:
        logging.warning("ℹ️  No active session found")
        print("\nℹ️  You are not logged in.")