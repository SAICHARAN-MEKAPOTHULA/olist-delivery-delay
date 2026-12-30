def parse_price(raw_value: str) -> float | None:
    """ Convert a string price to a non-negative float, or return None if invalid."""
    try:
        price = float(raw_value)
        if price < 0:
            raise ValueError(f"nagative price not allowed ({price})")
    except ValueError as e:
        print(f" [EXCEPT] Bad input {raw_value!r} -> {e}")
        return None
    else:
       print(f"  [ELSE]   Valid price parsed: {price:.2f}")
       return price
    finally:
        print("  [FINALLY] Completed parse_price() check.")


def check_file_exists(filepath: str) -> None:
    """Demonstrate catching FileNotFoundError cleanly."""
    try:
        f = open(filepath, "r")
    except FileNotFoundError as e:
        print(f"[MISSING FILE] Could not open {filepath!r} -> {e}")
    else:
        print(f"[OPENED] Successfully opened {filepath!r}")
        f.close()


if __name__ == "__main__":
    print("--- Test 1: ValueError & custom raise ---")
    for sample in ["120.50", "N/A", "-15.0"]:
        print(f"Testing {sample!r}:")
        result = parse_price(sample)
        print(f"  Returned -> {result}\n")

    print("--- Test 2: FileNotFoundError ---")
    check_file_exists("data/fake_orders.csv")
    check_file_exists("README.md") 

    