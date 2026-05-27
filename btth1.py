money = int(input('Nhập tổng tiền hóa đơn ban đầu: '));
if money > 500000:
    money = money * 0.9;
    discount = money * 0.1;
else:
    money = money;
    discount = money * 0;

print('--- HÓA ĐƠN THANH TOÁN RIKKEI STORE ---');
print(f'Số tiền được giảm giá: {discount} VND');
print(f'Tổng tiền khách phải trả: {money} VND')