from lcore import Lcore
from dataclasses import dataclass
from dotenv import load_dotenv
import os


load_dotenv()


@dataclass
class AppConfig:
    # General
    debug: bool = os.getenv("DEBUG", "False").lower() == "true"
    secret_key: str = os.getenv("SECRET_KEY", "dikshit-key")
    host: str = os.getenv("HOST", "0.0.0.0")
    port: int = int(os.getenv("PORT", 8080))

    # Database
    mongo_uri: str = os.getenv("APP_DB_URI", "mongodb://localhost:27017/tiktik")

    # CORS
    cors_origins: str = os.getenv("APP_CORS_ORIGIN", "*")

    # SMTP
    smtp_host: str = os.getenv("SMTP_HOST", "smtp.gmail.com")
    smtp_port: int = int(os.getenv("SMTP_PORT", 587))
    smtp_user: str = os.getenv("SMTP_USER", "")
    smtp_password: str = os.getenv("SMTP_PASSWORD", "")
    smtp_from: str = os.getenv("SMTP_FROM", "noreply@tiktik.app")
    smtp_use_tls: bool = os.getenv("SMTP_USE_TLS", "True").lower() == "true"

    # Uploads (optional)
    # max_upload_size: int = int(os.getenv("MAX_UPLOAD_SIZE", 10_485_760))
    # upload_dir: str = os.getenv("UPLOAD_DIR", "./uploads")


def configure_app(app: Lcore) -> AppConfig:
   

    config = AppConfig()

 
    print("[CONFIG] Loaded TikTik config:")
    print(config)

    
    env_path = os.path.join(os.path.dirname(__file__), '.env')
    if os.path.exists(env_path):
        app.config.load_dotenv(env_path)

    # Load from environment variables
    app.config.load_env('APP_', strip_prefix=True)

    #  Validate config )
    try:
        from schema import AppConfigSchema  
        app.config.validate_config(AppConfigSchema)
        print("[CONFIG] Configuration validated successfully")
    except ImportError:
        print("[CONFIG WARNING] AppConfigSchema not found, skipping validation")
    except ValueError as e:
        print(f"[CONFIG WARNING] {e}")

    return config


# Example usage:
if __name__ == "__main__":
    app = Lcore()
    config = configure_app(app)
    app.run(host=config.host, port=config.port, debug=config.debug)