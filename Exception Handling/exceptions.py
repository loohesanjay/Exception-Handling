import json

# COLORS: Safety Orange (#F97316), Concrete Gray (#F3F4F6), Deep Navy (#1E293B)

def safe_calc():
    """1. Safe Calculator with Error Handling"""
    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        result = num1 / num2
        return f"Calculation Success: {result}"
    except ZeroDivisionError:
        return "ERROR: Cannot divide by zero!"
    except ValueError:
        return "ERROR: Please enter numbers only!"

def atm_simulation(balance, withdrawal):
    """3. ATM Withdrawal Simulation"""
    try:
        if withdrawal > balance:
            raise ValueError("Insufficient funds!")
        if withdrawal <= 0:
            raise ValueError("Amount must be positive!")
        return f"Success! New balance: {balance - withdrawal}"
    except Exception as e:
        return f"ATM ERROR: {e}"

def run_homework():
    results = []
    # Test 1: Division
    results.append("--- Task 5: Division Check ---")
    results.append(atm_simulation(1000, 1500)) # Should fail
    results.append(atm_simulation(1000, 200))  # Should pass
    
    # Test 2: JSON Handling
    results.append("\n--- Task 9: JSON Reader ---")
    try:
        with open("data.json", "r") as f:
            data = json.load(f)
    except FileNotFoundError:
        results.append("FILE ERROR: data.json not found!")

    with open("error_logs.txt", "w") as f:
        f.write("\n".join(results))

if __name__ == "__main__":
    run_homework()
    print("Error handling simulation complete. Results in error_logs.txt")