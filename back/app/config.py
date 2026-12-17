from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # 应用
    app_host: str = "0.0.0.0"
    app_port: int = 8080

    # PostgreSQL
    db_host: str = "localhost"
    db_port: int = 5432
    db_name: str = "magicFeather"
    db_user: str = "root"
    db_password: str = ""

    # Redis
    redis_host: str = "localhost"
    redis_port: int = 6379
    redis_password: str = ""
    redis_db: int = 0

    # 邮件
    mail_host: str = "smtp.qq.com"
    mail_port: int = 587
    mail_username: str = ""
    mail_password: str = ""
    mail_code_expire_minutes: int = 5

    # CORS
    cors_allowed_origins: str = "http://localhost:5173,http://120.26.126.160,http://www.gezishan.top"
    cors_allowed_methods: str = "GET,POST,PUT,DELETE,OPTIONS"
    cors_allowed_headers: str = "*"
    cors_allow_credentials: bool = False
    cors_max_age: int = 3600

    # JWT
    jwt_secret_key: str = ""
    jwt_ttl_ms: int = 86400000
    jwt_token_name: str = "token"

    # 阿里云 OSS
    oss_endpoint: str = "oss-cn-beijing.aliyuncs.com"
    oss_bucket: str = "magic-feather"
    oss_access_key_id: str = ""
    oss_access_key_secret: str = ""
    oss_default_avatar: str = "https://magic-feather.oss-cn-beijing.aliyuncs.com/default-avatar.png"

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    @property
    def database_url(self) -> str:
        return (
            f"postgresql://{self.db_user}:{self.db_password}"
            f"@{self.db_host}:{self.db_port}/{self.db_name}"
        )


settings = Settings()
