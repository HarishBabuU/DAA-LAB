def ascending_and_descending(arr,choice):
    if choice == 'a':
        return sorted(arr)
    elif choice == 'd':
        return sorted(arr, reverse=True)
    
print("Enter a list of numbers separated by commas:")
list_input = input()
print("Do you want to sort in ascending (a) or descending (d) order?")
choice_input = input()
if choice_input == 'a':
    sorted_list = ascending_and_descending(list(map(int, list_input.split(','))), 'a')
    print("Sorted in ascending order:", sorted_list)
elif choice_input == 'd':
    sorted_list = ascending_and_descending(list(map(int, list_input.split(','))), 'd')
    print("Sorted in descending order:", sorted_list)
else:    print("Invalid choice. Please enter 'a' for ascending or 'd' for descending.")

