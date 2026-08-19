import requests
import logging
import getpass
from .secrets import login_key

def login():
    """Login usando GitHub Personal Access Token"""
    
    # Si ya hay sesión activa, preguntar si quiere cambiarla
    if login_key.is_logged_in():
        current_user = login_key.get_user_info()
        if current_user:
            print(f"\n⚠️  Already logged in as: {current_user['login']}")
            response = input("Do you want to switch to another user? (y/N): ").strip().lower()
            if response != 'y':
                print("Keeping current session.")
                return True
            else:
                # Hacer logout automático
                login_key.delete()
                print("Logged out. Proceeding with new login...")
    
    print("\n" + "="*60)
    print("🔐 GitHub Classroom Login")
    print("="*60)
    print("\n📋 Instructions:")
    print("1. Go to: https://github.com/settings/tokens")
    print("2. Generate a new token (classic)")
    print("3. Select scopes: repo, admin:org")
    print("4. Copy the token")
    print("\n" + "-"*60)
    
    token = getpass.getpass("🔑 Paste your token: ").strip()
    
    if not token:
        logging.error("❌ No token provided")
        return False
    
    # Verificar token
    try:
        response = requests.get(
            "https://api.github.com/user",
            headers={"Authorization": f"Bearer {token}"}
        )
        response.raise_for_status()
        
        user = response.json()
        
        # Guardar en memoria
        login_key.save(token)
        
        logging.info(f"✅ Logged in as: {user['login']}")
        print(f"\n👤 Logged in as: {user['login']}")
        print(f"📛 Name: {user.get('name', 'N/A')}")
        print(f"🔗 Profile: {user['html_url']}")
        return True
        
    except requests.exceptions.RequestException as e:
        logging.error(f"❌ Authentication failed: {e}")
        return False