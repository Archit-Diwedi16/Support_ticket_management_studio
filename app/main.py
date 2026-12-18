def main():
    print("welcome to Support Ticket Management Studio")
    print("We are here to help you manage your support tickets efficiently.")
    while True:
        print("Please Select the correct option to proceed")
        print("1. Create a new support ticket")
        print("2. View existing support tickets")
        print("3. exit")
        input_option = input("Enter your choice (1, 2, or 3): ")
        if input_option not in ("1", "2", "3"):
            print("Invalid option. Please select a valid option.")
            continue
        if(input_option == "1"):
            print("Ticket creation will be available soon.")
        if(input_option == "2"):
            print("Ticket viewing will be available soon.")
        if(input_option == "3"):
            print("Thank you for using Support Ticket Management Studio. Goodbye!")
            break



if __name__ == "__main__":
    main()