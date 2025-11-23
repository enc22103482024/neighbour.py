# Neighbour Program 

def get_neighbour_info():
    
    neighbour = {
        "Name": "Jane",
        "Age": 26,  
        "Occupation": "Nurse"
    }
    return neighbour


def display_neighbour(neighbour):
    
    print("\n--- Neighbour Information ---")
    print(f"Name: {neighbour['Name']}")
    print(f"Age: {neighbour['Age']}")
    print(f"Occupation: {neighbour['Occupation']}\n")


def main():
    neighbour = get_neighbour_info()
    display_neighbour(neighbour)

    
    main()


