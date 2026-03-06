def make_beverage(type="coffee", milk=False, sugar=False):
    print(f"Making {type}...")
    print("Boiling water... ✓")
    print("Steeping... ✓")
    if milk: print("Adding milk")
    if sugar: print("Adding sugar")
    print(f"\n☕ {type.capitalize()} ready! Enjoy!")
    
make_beverage("tea", milk=True, sugar=True)  