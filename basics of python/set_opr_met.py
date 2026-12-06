# Creating sets
a = {10, 20, 30, 40}
b = {30, 40, 50, 60}

# Adding elements
a.add(50)
print("Add:", a)

# Updating set
a.update([60, 70])
print("Update:", a)

# Removing elements
a.remove(20)
print("Remove:", a)

a.discard(100)
print("Discard:", a)

a.pop()
print("Pop:", a)

# Copy
c = a.copy()
print("Copy:", c)

# Clear
c.clear()
print("Clear:", c)

# Union
print("Union:", a.union(b))

# Intersection
print("Intersection:", a.intersection(b))

# Difference
print("Difference:", a.difference(b))

# Symmetric Difference
print("Symmetric Difference:", a.symmetric_difference(b))

# Membership
print("Membership:", 30 in a)

# Length
print("Length:", len(a))