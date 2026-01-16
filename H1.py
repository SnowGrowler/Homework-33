def recursive_length(lst):
    if not lst:            # base case: empty list
        return 0
    return 1 + recursive_length(lst[1:])  # 1 for head + length of tail

def main():
    user = input("Enter elements separated by spaces (leave blank for empty list): ").strip()
    if user == "":
        items = []
    else:
        items = user.split()   # split on whitespace
    print("List:", items)
    print("Length (recursive):", recursive_length(items))

if __name__ == "__main__":
    main()