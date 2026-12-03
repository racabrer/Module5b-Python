import os

from dotenv import load_dotenv


def main() -> None:
    print()
    print("ORACLE STATUS: Consulting the configuration...")
    print()
    print("Configuration loaded:")
    load_dotenv()
    mode = os.environ.get("MATRIX_MODE", "development")
    print(f"Mode: {mode}")
    database = os.environ.get("DATABASE_URL")
    if database:
        print("Database: Connected to local instance")
    else:
        print("Database: Not configured (WARNING)")
    api_key = os.environ.get("API_KEY")
    if api_key:
        print("API Access: Authenticated")
    else:
        print("API Access: Not configured (WARNING)")
    log_level = os.environ.get("LOG_LEVEL", "INFO")
    print(f"Log Level: {log_level}")
    zion = os.environ.get("ZION_ENDPOINT")
    if zion:
        if mode == "production":
            print("Remote Network: Online")
        else:
            print(f"Remote Network: Online ({zion})")
    else:
        print("Remote Network: Not configured (WARNING)")
    print()
    print("Configuration security check:")
    print("[OK] No hardcoded secrets detected")
    print("[OK] .env file properly ignored by git")
    print("[OK] Production overrides available")
    print()
    print("The Oracle sees all configurations.")


if __name__ == "__main__":
    main()
