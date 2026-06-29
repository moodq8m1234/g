#                                                ----functions----


#
def calculate_area(length, width):
    area = length * width
    return area

# الآن بدلاً من تكرار عملية الضرب، فقط ننادي الدالة
result = calculate_area(5, 10)
print(result) # الناتج سيكون 50