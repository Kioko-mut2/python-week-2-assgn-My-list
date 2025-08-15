# list_ops.py
# A clean, beginner-friendly script that prints results

def main():
    # Step 1: Create an empty list
    my_list = []

    # Step 2: Append elements to the list
    my_list.append(10)  # Add 10
    my_list.append(20)  # Add 20
    my_list.append(30)  # Add 30
    my_list.append(40)  # Add 40

    # Step 3: Insert value 15 at the second position (index 1)
    my_list.insert(1, 15)

    # Step 4: Extend the list with another list [50, 60, 70]
    my_list.extend([50, 60, 70])

    # Step 5: Remove the last element from the list (removes 70)
    my_list.pop()

    # Step 6: Sort the list in ascending order
    my_list.sort()

    # Step 7: Find the index of the value 30
    index_of_30 = my_list.index(30)

    # Output
    print("Index of 30:", index_of_30)
    print("Final list:", my_list)

if __name__ == "__main__":
    main()
