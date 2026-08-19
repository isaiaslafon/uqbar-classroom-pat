from .requests import request
from .secrets import login_key
import logging

def whoami_response():
    try:
        return request("GET", "https://api.github.com/user")
    except RuntimeError as e:
        logging.error(f"❌ {e}")
        return None

def print_whoami(response):
    if response is None:
        return
        
    user = response.json()
    logging.info(f"Login : {user['login']}")
    logging.info(f"Name  : {user.get('name') or '-'}")
    logging.info(f"Email : {user.get('email') or '-'}")
    logging.info(f"URL   : {user['html_url']}")

def whoami():
    response = whoami_response()
    if response:
        print_whoami(response)
    else:
        print("\n❌ Not logged in. Run 'classroom login' first.")