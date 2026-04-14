import sys
import importlib.util


def check_dependencies() -> bool:
    print("LOADING STATUS: Loading programs...\n")
    print("Checking dependencies:")
    
    packages: dict[str, str] = {
        'pandas': 'Data manipulation',
        'numpy': 'Numerical computation',
        'requests': 'Network access',
        'matplotlib': 'Visualization'
    }
    
    all_good: bool = True
    for pkg, desc in packages.items():
        # Utilisation de importlib pour vérifier sans crasher
        spec = importlib.util.find_spec(pkg)
        if spec is None:
            print(f"[MISSING] {pkg} - {desc} missing")
            all_good = False
        else:
            try:
                module = importlib.import_module(pkg)
                version = getattr(module, '__version__', 'unknown')
                print(f"[OK] {pkg} ({version}) - {desc} ready")
            except ImportError:
                print(f"[ERROR] {pkg} - Failed to import properly")
                all_good = False
                
    if not all_good:
        print("\nWARNING: Missing dependencies detected.")
        print("Please install them using pip or Poetry:")
        print("  pip install -r requirements.txt")
        print("  OR")
        print("  poetry install && poetry run python3 loading.py")
        
    return all_good


def run_analysis() -> None:
    # On importe ici de façon sûre car on sait que les paquets sont là
    import numpy as np
    import pandas as pd
    import matplotlib.pyplot as plt

    print("\nAnalyzing Matrix data...")
    data_points: int = 1000
    print(f"Processing {data_points} data points...")
    
    # Génération de données aléatoires pour simuler le code de la Matrice
    matrix_data = np.random.normal(loc=50, scale=15, size=data_points)
    df = pd.DataFrame(matrix_data, columns=['Code_Stream_Length'])
    
    print("Generating visualization...")
    plt.figure(figsize=(10, 6))
    plt.hist(df['Code_Stream_Length'], bins=30, color='lime', edgecolor='darkgreen')
    plt.title('Matrix Code Stream Distribution', color='lime')
    plt.xlabel('Stream Length', color='lime')
    plt.ylabel('Frequency', color='lime')
    
    # Application du thème "Matrice" (fond noir)
    plt.gca().set_facecolor('black')
    plt.gcf().set_facecolor('black')
    plt.gca().tick_params(colors='lime')
    
    plt.savefig('matrix_analysis.png')
    print("\nAnalysis complete!")
    print("Results saved to: matrix_analysis.png")


def main() -> None:
    if check_dependencies():
        run_analysis()


if __name__ == "__main__":
    main()