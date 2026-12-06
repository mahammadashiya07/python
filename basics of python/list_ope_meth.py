# Creating a list
a = [10, 20, 30, 40, 50]

# Accessing elements
print("Access:", a[0])
print("Negative Index:", a[-1])

# Updating elements
a[1] = 25
print("Update:", a)

# Adding elements
a.append(60)
print("Append:", a)

a.insert(1, 15)
print("Insert:", a)

a.extend([70, 80])
print("Extend:", a)

# Removing elements
a.remove(30)
print("Remove:", a)

a.pop()
print("Pop:", a)

a.clear()
print("Clear:", a)

# Creating another list
a = [10, 20, 30, 20, 40, 50]

# Index
print("Index:", a.index(30))

# Count
print("Count:", a.count(20))

# Sorting
a.sort()
print("Sort:", a)

# Reverse
a.reverse()
print("Reverse:", a)

# Copy
b = a.copy()
print("Copy:", b)

# Slicing
print("Slicing:", a[1:4])

# Concatenation
x = [1, 2, 3]
y = [4, 5, 6]
print("Concatenation:", x + y)

# Repetition
print("Repetition:", x * 2)

# Membership
print("Membership:", 20 in a)

# Length
print("Length:", len(a))