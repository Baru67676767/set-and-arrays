# PART 1: create two fruit baskets as sets
basket1 = {"apple", "banana", "mango", "apple", "grape"}
basket2 = {"mango", "kiwi", "banana", "kiwi"}
print("Basket 1:", basket1)
print("Basket 2:", basket2)

# PART 2: Add a new fruit to basket1
basket1.add("orange")
print("Basket 1 after adding orange:", basket1)

# PART 3: Find fruits common to both baskets
common_fruits = basket1.intersection(basket2)
print("Fruits in both baskets:", common_fruits)

# PART 4: create an array of fruit counts using the array module
import array as arr
fruit_counts = arr.array('i', [3, 5, 2, 4])
print("Fruit counts array:", fruit_counts)

# PART 5: Add new fruit counts to the array
fruit_counts.insert(0, 1)
fruit_counts.append(6)
print("fruit counts after adding items:", fruit_counts)

#part 6: count how many time the number 4 appears in the array
count_of_4 = fruit_counts.count(4)
print("number of times 4 appears:", count_of_4)

#part 7 : reverse the order of the fruit counts array
fruit_counts.reverse()
print("reserved fruits counts array:", fruit_counts)

#part 8 : print the final class fruit basket organizer summary
print("")
print("========= CLASS FRUIT BASKET ORGANIZER =============")
print("basket 1:", basket1)
print("basket 2:" , basket2)
print("shared fruits:", common_fruits)
print("fruit counts" , fruit_counts)
print("=============================")