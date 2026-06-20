#that is advance calculator using eval fuction 
first_num = input ("Enter your first number: ")
second_num = input ("Enter your second number: ")
operator = input ("Enter your operator (+, -, *, /): ")
result = first_num + operator + second_num
ai= eval (result)
print ("your result is:",ai)
del first_num, second_num, operator, result, ai+
