
inventory_quantity = int (input ("vui lòng nhập số lượng tồn kho : "))

#Câu 1: Khởi động - Phân loại tình trạng hàng hóa
if (inventory_quantity >= 50) :
    print ("Tình trạng: Hàng đầy kho")
elif ( 10 <= inventory_quantity and inventory_quantity < 50 ) :
    print("Tình trạng: Mức an toàn") 
else :
    print( "Tình trạng: Sắp hết hàng, cần báo cáo nhập thêm") 
    
    
#Câu 2: Vận dụng - Thống kê hàng lỗi thu hồi 
defective_items = 0 
while True :
    defective_items = int (input ("nhập số lượng hàng lỗi của từng quầy : "))
    
    if defective_items == -1 :
        break 
    if defective_items != -1 :
        defective_items += inventory_quantity 
        print("Tổng số hàng lỗi thu hồi trong ngày là:" ,defective_items )
    
           