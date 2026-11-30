def main() -> None:
    print()
    print("REAGENT STATUS: Loading reagents...")
    print()
    print("Checking dependencies:")
    all_present = True
    try:
        import pandas
        print(f"[OK] pandas ({pandas.__version__}) - Data manipulation ready")
    except ImportError:
        print("[MISSING] pandas - Data manipulation not ready")
        print("  Install with pip: pip install -r ex0/requirements.txt")
        print("  Install with Poetry: poetry install")
        all_present = False
    try:
        import numpy
        print(f"[OK] numpy ({numpy.__version__}) - Numerical "
              "computation ready")
    except ImportError:
        print("[MISSING] numpy - Numerical computation not ready")
        print("  Install with pip: pip install -r ex0/requirements.txt")
        print("  Install with Poetry: poetry install")
        all_present = False
    print()
    print("pip vs Poetry:")
    print("  requirements.txt declares what to install; pip resolves it at "
          "install time.")
    print("  pyproject.toml declares the same constraints, and Poetry "
          "pins the resolved")
    print("  versions in poetry.lock so every install is identical.")
    print()
    if all_present:
        print("All reagents present and accounted for.")


if __name__ == "__main__":
    main()
