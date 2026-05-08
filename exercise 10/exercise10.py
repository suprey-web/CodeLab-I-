# Function to determine if a number is even or odd
def check_even_odd(n):
    if n % 2 == 0:
        return "even"
    else:
        return "odd"

# Main execution flow
def main():
    # Capture user input and evaluate parity
    num = int(input("Enter a number: "))
    message = check_even_odd(num)
    print(num, "is", message)

if __name__ == "__main__":
    main()