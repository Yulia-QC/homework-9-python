import json
from builtins import id

#Завдання 1: Умови та масиви
array = [4, 4, 8, 3, 3, 3, 2, 4, 4]

task1 = 'Вивести кожен елемент масиву.'
print(task1)
for x in array:
 print(x)

task2 = 'Вивести перші 3 елементи масиву'
print(task2)
for index in range(3):
    print(array[index])

task3 = 'Вивести суму всіх елементів'
print(task3)
sum_array = 0
for x in array:
    sum_array = sum_array + x
print(sum_array)

task4 = 'Вивести суму всіх елементів окрім елемента що = 4'
print(task4)
sum2_array = 0
for x in array:
    if x != 4:
        sum2_array = sum2_array + x
print(sum2_array)

#Завдання 2: Ваше завдання — зчитати файл lists.json
task5 = 'Ваше завдання — зчитати файл lists.json, знайти всі обєкти lists і вивести на екран їхні ID та name.'
print(task5)
with open('lists.json', 'r') as test_lists:
    data = json.load(test_lists)

    for item in data ['lists']:
        print(f"ID: {item['id']}, Name: {item['name']}")
