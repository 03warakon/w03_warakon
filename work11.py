# เรียงลำดับ
score = [1,5,7,15,90,90,4,4,90,44]
score_copy=score.copy()
# print(score_copy)

# เรียงค่า
# score_copy.sort()
# score_copy.sort(reverse=True)

# หาตำแหน่งของค่า
# if 90 in score_copy:
    # position =score_copy.index(90)
    # print("ต่ำแหน่งอยู่ที่ index = ", position )

# การนับจำนวนซ้ำ
count_score_90 = score_copy.count(90) 
# print(count_score_90)

numbers = [1,2,3,4,5,6,7,8,9]
numbers_copy = numbers.copy()
numbers_copy1 = numbers.copy()
numbers.reverse()
print(numbers)
print(id(numbers))

num_reverse = numbers_copy.sort(reverse=True)
print(numbers_copy)
print(id(numbers_copy))

numbers_copy1.sort(reverse=True)
print(numbers_copy1)
print(id(numbers_copy1))

