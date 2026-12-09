sum_squares=0
for i in range(1,101):
    sum_squares=sum_squares+pow(i,2)
print(sum_squares)
square_sum=0
for x in range(1,101):
    square_sum=square_sum+x
y=pow(square_sum,2)
print(y)
diff=y-sum_squares
print(diff)

