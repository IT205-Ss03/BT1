# Biến total_budget ko được cộng dồn mà chỉ giữ lại giá trị nhập lần cuối là vì :
# Đã khai báo total_budget trong vòng lặp for, mỗi lần lặp thì biến này được 
# set lại = 0 .
# lỗi kinh điển : 
    #Khai báo biến tích lũy bên trong vòng lặp thay vì trước vòng lặp.
    #Dẫn đến việc biến bị “reset” mỗi lần lặp, mất toàn bộ dữ liệu trước đó.
    
print("- phhan mem tinh tong luong -")
total_budget = 0

for employee in range(1,4):
    salary = int(input(f"moi ban nhap luong cua nhân viên thứ {employee} :"))
    total_budget += salary
    
print("tong ngan sach can chuan bi la :",total_budget)