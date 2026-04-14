# Title: Smart Input Program

def main():
    name = input("Enter name: ")
    age = int(input("Enter age: "))
    hobby = input("Enter hobby: ")

    if age < 18:
        category = "Young"
    elif age < 60:
        category = "Adult"
    else:
        category = "Senior"

    print(f"\nHello {name}! You are an {category} who enjoys {hobby}.")

if __name__ == "__main__":
    main()