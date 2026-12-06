# Creating tuples
a = (10, 20, 30, 40)
b = (30, 40, 50, 60)
print("Access:", a[0])
print("Negative Index:", a[-1])
print("Slicing:", a[1:3])
print("Concatenation:", a + b)
print("Repetition:", a * 2)
print("Membership:", 20 in a)
print("Length:", len(a))
c = (10, 20, 10, 30, 10)
print("Count:", c.count(10))
print("Index:", a.index(30))
print("Minimum:", min(a))
print("Maximum:", max(a))
print("Sum:", sum(a))
print("Sorted:", sorted(a))
print("Iteration:")
for i in a:
    print(i)
x = 100, 200, 300
print("Packing:", x)
p, q, r = x
print("Unpacking:", p, q, r)
lst = [1, 2, 3, 4]
print("List to Tuple:", tuple(lst))
print("Tuple to List:", list(a))