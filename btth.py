from tabulate import tabulate
class Product:
    def __init__(self, product_id, name, price, quantity_sold, discount):
        self.id = product_id
        self.name = name
        self.price = price
        self.quantity_sold = quantity_sold
        self.discount = discount
        self.total_revenue = 0
        self.revenue_type = ""
        self.calculate_revenue()
        self.classify_revenue()
    def calculate_revenue(self):
        revenue = self.price * self.quantity_sold - self.discount
        self.total_revenue = max(0, revenue)
    def classify_revenue(self):
        if self.total_revenue < 5000000:
            self.revenue_type = "Thấp"
        elif self.total_revenue < 20000000:
            self.revenue_type = "Trung bình"
        elif self.total_revenue < 50000000:
            self.revenue_type = "Khá"
        else:
            self.revenue_type = "Cao"
class ProductManager:
    def __init__(self):
        self.products = []
    def find_by_id(self, product_id):
        for product in self.products:
            if product.id == product_id:
                return product
        return None
    def add_product(self):
        product_id = input("Nhập mã sản phẩm: ").strip()
        if not product_id:
            print("Mã sản phẩm không được rỗng!")
            return
        if self.find_by_id(product_id):
            print("Mã sản phẩm đã tồn tại!")
            return
        name = input("Nhập tên sản phẩm: ").strip()
        if not name:
            print("Tên sản phẩm không được rỗng!")
            return
        price = input_float("Nhập giá bán: ", 0)
        quantity_sold = input_int("Nhập số lượng đã bán: ", 0, 10000)
        discount = input_float("Nhập giảm giá: ", 0)
        product = Product(
            product_id,
            name,
            price,
            quantity_sold,
            discount
        )
        self.products.append(product)
        print("Thêm sản phẩm thành công.")
    def show_all(self):
        if not self.products:
            print("Danh sách sản phẩm đang rỗng!")
            return
        data = []
        for product in self.products:
            data.append([
                product.id,
                product.name,
                product.price,
                product.quantity_sold,
                product.discount,
                product.total_revenue,
                product.revenue_type
            ])
        print(tabulate(
            data,
            headers=[
                "Mã SP",
                "Tên sản phẩm",
                "Giá bán",
                "SL bán",
                "Giảm giá",
                "Doanh thu",
                "Loại"
            ],
            tablefmt="grid"
        ))
    def update_product(self):
        product_id = input("Nhập mã sản phẩm cần cập nhật: ").strip()
        product = self.find_by_id(product_id)
        if not product:
            print("Không tìm thấy sản phẩm cần cập nhật!")
            return
        product.price = input_float("Nhập giá bán mới: ", 0)
        product.quantity_sold = input_int(
            "Nhập số lượng bán mới: ", 0,10000)
        product.discount = input_float("Nhập giảm giá mới: ", 0)
        product.calculate_revenue()
        product.classify_revenue()
        print("Cập nhật sản phẩm thành công!")
    def delete_product(self):
        product_id = input("Nhập mã sản phẩm cần xóa: ").strip()
        product = self.find_by_id(product_id)
        if not product:
            print("Không tìm thấy sản phẩm cần xóa!")
            return
        confirm = input(
            "Bạn có chắc muốn xóa sản phẩm này không? (Y/N): ").strip().lower()
        match confirm:
            case "y":
                self.products.remove(product)
                print("Xóa sản phẩm thành công!")
            case "n":
                print("Đã hủy thao tác xóa!")
            case _:
                print("Lựa chọn không hợp lệ!")
    def search_product(self):
        keyword = input("Nhập từ khóa tìm kiếm: ").strip().lower()
        results = []
        for product in self.products:
            if keyword in product.name.lower():
                results.append([
                    product.id,
                    product.name,
                    product.price,
                    product.quantity_sold,
                    product.discount,
                    product.total_revenue,
                    product.revenue_type
                ])
        if not results:
            print("Không tìm thấy sản phẩm phù hợp!")
            return
        print(tabulate(
            results,
            headers=[
                "Mã SP",
                "Tên sản phẩm",
                "Giá bán",
                "SL bán",
                "Giảm giá",
                "Doanh thu",
                "Loại"
            ],
            tablefmt="grid"
        ))
    def statistics(self):
        if not self.products:
            print("Chưa có dữ liệu để thống kê!")
            return
        stats = {
            "Thấp": 0,
            "Trung bình": 0,
            "Khá": 0,
            "Cao": 0
        }
        for product in self.products:
            stats[product.revenue_type] += 1
        data = []
        for revenue_type, quantity in stats.items():
            data.append([revenue_type, quantity])
        print(tabulate(
            data,
            headers=[
                "Phân loại doanh thu",
                "Số lượng sản phẩm"
            ],
            tablefmt="grid"
        ))
def input_float(message, minimum):
    while True:
        try:
            value = float(input(message))
            if value < minimum:
                print(f"Giá trị phải >= {minimum}")
                continue
            return value
        except ValueError:
            print("Vui lòng nhập số hợp lệ!")
def input_int(message, minimum, maximum):
    while True:
        try:
            value = int(input(message))
            if value < minimum or value > maximum:
                print(
                    f"Giá trị phải từ {minimum} đến {maximum}"
                )
                continue
            return value
        except ValueError:
            print("Vui lòng nhập số nguyên hợp lệ!")
def show_menu():
    print("================ MENU ================")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Thêm sản phẩm mới")
    print("3. Cập nhật sản phẩm")
    print("4. Xóa sản phẩm")
    print("5. Tìm kiếm sản phẩm")
    print("6. Thống kê doanh thu")
    print("7. Thoát")
    print("=====================================")
def load_sample_data(manager):
    manager.products.extend([
        Product("SP001", "Laptop Dell", 15000000, 3, 2000000),
        Product("SP002", "Chuot Logitech", 350000, 20, 500000),
        Product("SP003", "Ban phim co AKKO", 1200000, 10, 1000000),
        Product("SP004", "Man hinh Samsung", 4500000, 5, 0),
        Product("SP005", "Tai nghe Sony", 2500000, 1, 0)
    ])
def case_show_all(manager):
    manager.show_all()
def case_add_product(manager):
    manager.add_product()
def case_update_product(manager):
    manager.update_product()
def case_delete_product(manager):
    manager.delete_product()
def case_search_product(manager):
    manager.search_product()
def case_statistics(manager):
    manager.statistics()
def main():
    manager = ProductManager()
    load_sample_data(manager)
    while True:
        show_menu()
        choice = input("Nhập lựa chọn của bạn: ").strip()
        match choice:
            case "1":
                case_show_all(manager)
            case "2":
                case_add_product(manager)
            case "3":
                case_update_product(manager)
            case "4":
                case_delete_product(manager)
            case "5":
                case_search_product(manager)
            case "6":
                case_statistics(manager)
            case "7":
                print("Cảm ơn bạn đã sử dụng hệ thống quản lý sản phẩm!")
                break
            case _:
                print("Lựa chọn không hợp lệ!")
if __name__ == "__main__":
    main()