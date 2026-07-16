devices =[]

while True: 
    print("\n=====Network Device Logger=====")
    print("1.Add Device")
    print("2.View Devices")
    print("3.Exit")

    choice=input("Enter your choice:")

    if choice=="1":
        name=input("Enter device name:")
        ip=input("Enter IP address:")

        device={
            "name":name,
            "ip":ip 
        }

        devices.append(device) 

        with open("devices.txt","a") as file:
            file.write(f"{name},{ip}\n")

        print("Device added successfully!")

    elif choice == "2":
        print("\nRegisted Devices")

        with open("devices.txt","r") as file:
            for line in file:

                name,ip = line.strip().split(",")
                print(f"{name}-{ip}")
                

    elif choice =="3":
        print("Goodbye!")
        break

    else:
        print("Invalid choice!")


