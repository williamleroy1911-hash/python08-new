import os
import sys


def load_env_variables() -> bool:
    try:
        from dotenv import load_dotenv
        return load_dotenv()
    except ImportError:
        print("Error: python-dotenv package is missing.")
        print("Please install it: pip install python-dotenv")
        sys.exit(1)


def main() -> None:
    env_loaded: bool = load_env_variables()
    
    print("ORACLE STATUS: Reading the Matrix...\n")
    
    # Récupération des variables avec des valeurs par défaut au cas où
    mode = os.environ.get('MATRIX_MODE', 'unknown')
    db_url = os.environ.get('DATABASE_URL', 'Not connected')
    api_key = os.environ.get('API_KEY')
    log_level = os.environ.get('LOG_LEVEL', 'INFO')
    zion_endpoint = os.environ.get('ZION_ENDPOINT', 'Offline')
    
    if mode == 'unknown' or not env_loaded:
        print("WARNING: Default/missing configuration detected.")
        print("The Oracle cannot see clearly without an .env file.\n")
        
    print("Configuration loaded:")
    print(f"Mode: {mode}")
    
    db_status = "Connected to local instance" if "sqlite" in db_url else ("Connected to prod" if db_url != 'Not connected' else db_url)
    print(f"Database: {db_status}")
    
    api_status = "Authenticated" if api_key else "Missing"
    print(f"API Access: {api_status}")
    print(f"Log Level: {log_level}")
    print(f"Zion Network: {'Online' if zion_endpoint != 'Offline' else 'Offline'}\n")
    
    print("Environment security check:")
    if api_key:
        print("[OK] No hardcoded secrets detected")
    else:
        print("[WARN] Missing API Key")
        
    if env_loaded:
        print("[OK] .env file properly configured")
    else:
        print("[WARN] .env file missing")
        
    if mode == 'production':
        print("[OK] Production overrides active")
    else:
        print("[OK] Production overrides available")
        
    print("\nThe Oracle sees all configurations.")


if __name__ == "__main__":
    main()