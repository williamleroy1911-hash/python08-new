import sys
import os
import site


def is_virtual_env() -> bool:
    # La méthode standard Python pour détecter un venv
    return sys.prefix != sys.base_prefix


def main() -> None:
    if not is_virtual_env():
        print("MATRIX STATUS: You're still plugged in\n")
        print(f"Current Python: {sys.executable}")
        print("Virtual Environment: None detected\n")
        print("WARNING: You're in the global environment!")
        print("The machines can see everything you install.\n")
        
        print("To enter the construct, run:")
        print("python3 -m venv matrix_env")
        print("source matrix_env/bin/activate # On Unix")
        print("matrix_env\\Scripts\\activate # On Windows\n")
        print("Then run this program again.")
    else:
        print("MATRIX STATUS: Welcome to the construct\n")
        print(f"Current Python: {sys.executable}")
        
        env_name = os.path.basename(sys.prefix)
        print(f"Virtual Environment: {env_name}")
        print(f"Environment Path: {sys.prefix}\n")
        
        print("SUCCESS: You're in an isolated environment!")
        print("Safe to install packages without affecting")
        print("the global system.\n")
        
        # Récupération du chemin d'installation des paquets
        if hasattr(site, 'getsitepackages'):
            paths = site.getsitepackages()
        else:
            paths = [os.path.join(sys.prefix, 'lib', f'python{sys.version_info.major}.{sys.version_info.minor}', 'site-packages')]
            
        print("Package installation path:")
        print(paths[0])


if __name__ == "__main__":
    main()