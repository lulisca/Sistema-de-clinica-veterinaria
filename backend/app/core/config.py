from dotenv import load_dotenv
load_dotenv()
import os


def env_bool(name: str, default: bool = False) -> bool:
    value = os.getenv(name)
    if value is None:
        return default
    return value.strip().lower() in {'1', 'true', 'yes', 'on'}


def normalizar_url_banco(url: str) -> str:
    # A Neon (pela Vercel) entrega "postgres://..." ou "postgresql://...".
    # O SQLAlchemy precisa saber que o driver é o psycopg 3, o único instalado.
    for prefixo in ('postgres://', 'postgresql://'):
        if url.startswith(prefixo):
            return 'postgresql+psycopg://' + url[len(prefixo):]
    return url

class Settings:
    app_name = os.getenv('APP_NAME', 'Fila Virtual API')
    database_url = normalizar_url_banco(os.getenv('DATABASE_URL', 'sqlite:///./fila_virtual.db'))
    jwt_secret = os.getenv('JWT_SECRET', 'change-me-in-production')
    jwt_exp_minutes = int(os.getenv('JWT_EXP_MINUTES', '480'))
    _fixed_notice = os.getenv('DEFAULT_FIXED_NOTICE_MINUTES')
    default_fixed_notice_minutes = int(_fixed_notice) if _fixed_notice else None
    _location_retention = os.getenv('LOCATION_RETENTION_MINUTES')
    location_retention_minutes = int(_location_retention) if _location_retention else None
    min_samples_for_estimate = int(os.getenv('MIN_SAMPLES_FOR_ESTIMATE', '3'))
    min_plausible_service_minutes = float(os.getenv('MIN_PLAUSIBLE_SERVICE_MINUTES', '1'))
    allow_mocked_estimates = env_bool('ALLOW_MOCKED_ESTIMATES', False)
    cors_origins = [x.strip() for x in os.getenv('CORS_ORIGINS', '*').split(',') if x.strip()]

settings = Settings()
