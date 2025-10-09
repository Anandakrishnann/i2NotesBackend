from pathlib import Path
from dotenv import load_dotenv
import os

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / '.env')

print("BASE_DIR:", BASE_DIR)
print(".env file path:", BASE_DIR / '.env')
print("Does .env exist?", (BASE_DIR / '.env').exists())
print("\nEnvironment variables:")
print("SECRET_KEY:", os.environ.get('SECRET_KEY'))
print("DEBUG:", os.environ.get('DEBUG'))
print("MYSQL_HOST:", os.environ.get('MYSQL_HOST'))
print("MYSQL_DATABASE:", os.environ.get('MYSQL_DATABASE'))
print("MYSQL_USER:", os.environ.get('MYSQL_USER'))
print("MYSQL_PASSWORD:", os.environ.get('MYSQL_PASSWORD'))