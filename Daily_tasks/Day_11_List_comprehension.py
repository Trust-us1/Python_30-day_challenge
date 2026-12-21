""" prices = [100, 250, 400, 50]
Use a list comprehension to add a ₦50 delivery fee to every price.
Save the result as with_delivery and print it.

Expected output:

[150, 300, 450, 100] """

prices = [100, 250, 400, 50]
with_delivery = [p + 50 for p in prices]
print(with_delivery)


""" Challenge 2

names = ["ada", "tunde", "chioma", "bayo"]
Use one list comprehension to keep only the names longer than 4 letters, with the first letter in capitals.
Save the result as long_names and print it.
Then print how many names are in long_names.

Expected output:

['Tunde', 'Chioma'] """

names = ["ada", "tunde", "chioma", "bayo"]
long_names = [n.capitalize() for n in names if len(n) > 4]
print(long_names)
print(len(long_names))