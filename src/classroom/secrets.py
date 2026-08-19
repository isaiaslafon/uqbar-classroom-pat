import os
import logging

class HybridKey:
    """Token en memoria o variable de entorno con soporte para logout"""
    def __init__(self):
        self._token = None
        self._is_logged_in = False
        self._env_var = "GITHUB_TOKEN"
    
    def save(self, value):
        self._token = value
        self._is_logged_in = True
        logging.debug("Token stored in memory")
    
    def get(self):
        # Primero intentar variable de entorno
        env_token = os.getenv(self._env_var)
        if env_token:
            return env_token
        
        # Luego memoria
        if not self._is_logged_in or not self._token:
            raise RuntimeError("Not logged in. Run 'classroom login' or set GITHUB_TOKEN env var")
        return self._token
    
    def delete(self):
        """Logout - limpia el token de memoria"""
        self._token = None
        self._is_logged_in = False
        logging.debug("Token cleared from memory")
    
    def headers(self):
        return {
            "Authorization": f"Bearer {self.get()}",
            "Accept": "application/vnd.github.v3+json",
        }
    
    def is_logged_in(self):
        if os.getenv(self._env_var):
            return True
        return self._is_logged_in and self._token is not None
    
    def get_user_info(self):
        """Obtener información del usuario actual (si está logueado)"""
        if not self.is_logged_in():
            return None
        
        try:
            import requests
            response = requests.get(
                "https://api.github.com/user",
                headers=self.headers()
            )
            if response.status_code == 200:
                return response.json()
        except:
            pass
        return None

login_key = HybridKey()