#!/usr/bin/env python3
"""
Simple Temperature Converter CLI
Supports conversions between Celsius, Fahrenheit and Kelvin.
"""

def c_to_f(c): return c * 9/5 + 32
def c_to_k(c): return c + 273.15
def f_to_c(f): return (f - 32) * 5/9
def f_to_k(f): return c_to_k(f_to_c(f))
def k_to_c(k): return k - 273.15
def k_to_f(k): return c_to_f(k_to_c(k))

def parse_input(value_str):
    try:
        return float(value_str)
    except ValueError:
        raise ValueError("Please enter a numeric value.")

def print_menu():
    print("\nTemperature Converter")
    print("---------------------")
    print("1) Celsius -> Fahrenheit")
    print("2) Celsius -> Kelvin")
    print("3) Fahrenheit -> Celsius")
    print("4) Fahrenheit -> Kelvin")
    print("5) Kelvin -> Celsius")
    print("6) Kelvin -> Fahrenheit")
    print("7) Batch convert (CSV input)")
    print("0) Exit")

def single_convert(choice):
    val = input("Enter value: ").strip()
    try:
        num = parse_input(val)
    except ValueError as e:
        print(e)
        return

    if choice == '1':
        out = c_to_f(num); print(f"{num} °C = {out:.2f} °F")
    elif choice == '2':
        out = c_to_k(num); print(f"{num} °C = {out:.2f} K")
    elif choice == '3':
        out = f_to_c(num); print(f"{num} °F = {out:.2f} °C")
    elif choice == '4':
        out = f_to_k(num); print(f"{num} °F = {out:.2f} K")
    elif choice == '5':
        out = k_to_c(num); print(f"{num} K = {out:.2f} °C")
    elif choice == '6':
        out = k_to_f(num); print(f"{num} K = {out:.2f} °F")

def batch_convert():
    """
    Simple CSV-style batch: each line "value,unit" e.g. "100,C" or "32,F" or "300,K"
    Type 'done' to finish and see results.
    """
    print("Enter values one per line in format: value,unit  (units: C, F, K). Type 'done' to finish.")
    rows = []
    while True:
        line = input().strip()
        if not line:
            continue
        if line.lower() == 'done':
            break
        parts = [p.strip() for p in line.split(',')]
        if len(parts) != 2:
            print("Bad format. Use: 100,C")
            continue
        val_str, unit = parts
        try:
            val = parse_input(val_str)
        except ValueError as e:
            print(e)
            continue
        unit = unit.upper()
        if unit == 'C':
            rows.append((val, 'C', f"{c_to_f(val):.2f} F", f"{c_to_k(val):.2f} K"))
        elif unit == 'F':
            rows.append((val, 'F', f"{f_to_c(val):.2f} C", f"{f_to_k(val):.2f} K"))
        elif unit == 'K':
            rows.append((val, 'K', f"{k_to_c(val):.2f} C", f"{k_to_f(val):.2f} F"))
        else:
            print("Unknown unit. Use C, F or K.")
    if not rows:
        print("No inputs given.")
        return
    print("\nResults:")
    for r in rows:
        val, unit, conv1, conv2 = r
        print(f"{val} {unit}  ->  {conv1}  |  {conv2}")

def main():
    while True:
        print_menu()
        choice = input("Choose option: ").strip()
        if choice == '0':
            print("Bye!")
            break
        if choice in {'1','2','3','4','5','6'}:
            single_convert(choice)
        elif choice == '7':
            batch_convert()
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
