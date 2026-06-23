class Vehicle:
    def __init__(self, id, vehicle_name, license_plate, base_maintenance_fee, kilometers, cost_per_km):
        self.id = id
        self.vehicle_name = vehicle_name
        self.license_plate = license_plate
        self.base_maintenance_fee = base_maintenance_fee
        self.kilometers = kilometers
        self.cost_per_km = cost_per_km
        self.total_maintenance_cost = 0
        self.maintenance_type = ""

    def calculate_maintenance_cost(self):
        self.total_maintenance_cost = self.base_maintenance_fee + self.kilometers * self.cost_per_km
        if self.total_maintenance_cost < 0:
            self.total_maintenance_cost = 0
        
    def classify_maintenance(self):
        if self.total_maintenance_cost < 1000000:
            self.maintenance_type = "Thấp"
        elif self.total_maintenance_cost < 5000000:
            self.maintenance_type = "Trung bình"
        elif self.total_maintenance_cost < 15000000:
            self.maintenance_type = "Cao"
        else:
            self.maintenance_type = "Rất cao"

class VehicleManager:
    def __init__(self):
        self.vehicles = []
    
    def add_vehicle(self):
        vehicle_id = input("Nhập ID phương tiện: ").strip()
        while True:
            if vehicle_id == "" or vehicle_id in self.vehicles:
                print("ID phương tiện không được rỗng hoặc đã tồn tại")
                vehicle_id = input("Nhập ID phương tiện: ").strip()
            else:
                break
        vehicle_name = input("Nhập tên phương tiện: ").strip()
        while True:
            if vehicle_name == "":
                print("Tên phương tiện không được rỗng")
                vehicle_name = input("Nhập tên phương tiện: ").strip()
            else:
                break
        license_plate = input("Nhập biển số xe: ").strip()
        while True:
            if license_plate == "" or license_plate in self.vehicles:
                print("Biển số xe không được rỗng hoặc đã tồn tại")
                license_plate = input("Nhập biển số xe: ").strip()
            else:
                break
        base_maintenance_fee = float(input("Nhập chi phí bảo dưỡng cơ bản: ").strip())
        while True:
            if base_maintenance_fee < 0:
                print("Chi phí bảo dưỡng cơ bản phải lớn hơn hoặc bằng 0")
                base_maintenance_fee = float(input("Nhập chi phí bảo dưỡng cơ bản: ").strip())
            else:
                break
        kilometers = float(input("Nhập số km đã đi: "))
        while True:
            if kilometers < 0:
                print("Số km đã đi phải lớn hơn hoặc bằng 0")
                kilometers = float(input("Nhập số km đã đi: "))
            else:
                break
        cost_per_km = float(input("Nhập chi phí trên mỗi km: "))
        while True:
            if cost_per_km < 0:
                print("Chi phí bảo dưỡng mỗi km phải lớn hơn hoặc bằng 0")
                cost_per_km = float(input("Nhập chi phí trên mỗi km: "))
            else:
                break
        new_vehicle = Vehicle(vehicle_id, vehicle_name, license_plate, base_maintenance_fee, kilometers, cost_per_km)
        new_vehicle.calculate_maintenance_cost()
        new_vehicle.classify_maintenance()
        self.vehicles.append(new_vehicle)
        print("Thêm phương tiện thành công!")
    
    def show_all(self):
        if not self.vehicles:
            print("Danh sách trống")
            return
        print(f'{'Mã phương tiện':<15}{'Tên phương tiện':<25}{'Biển số xe':<15}{'Phí bảo trì cố định':<25}{'Số km đã đi':<15}{'Chi phí bảo trì theo mỗi km':<20}{'Tổng chi phí bảo trì':<25}{'Phân loại chi phí bảo trì':<25}')
        for vehicle in self.vehicles:
            print(f'{vehicle.id:<15}{vehicle.vehicle_name:<25}{vehicle.license_plate:<15}{vehicle.base_maintenance_fee:<25}{vehicle.kilometers:<15}{vehicle.cost_per_km:<20}{vehicle.total_maintenance_cost:<25}{vehicle.maintenance_type:<25}')
        pass

    def update_vehicle(self):
        update_id = input("Nhập mã phương tiện cần cập nhật: ")
        for vehicle in self.vehicles:
            if vehicle.id == update_id:
                break
            else:
                print("Không tìm thấy")
            break
        pass
    def delete_vehicle(self):
        delete_id = input("Nhập mã phương tiện cần xóa: ")
        for vehicle in self.vehicles:
            if vehicle.id == delete_id:
                choice = input("Bạn có chắc muốn xóa phương tiện này không? (Y/N): ")
                if choice == "Y":
                    self.vehicles.remove(vehicle)
                    print("Xóa phương tiện thành công")
                elif choice == "N":
                    print("Hủy thao tác xóa")
                else:
                    print("Lựa chọn không hợp lệ")
                return
        print("Không tìm thấy phương tiện")
        pass

    def search_vehicle(self):
        search_keyword = input("Nhập tên phương tiện or biển số xe cần tìm kiếm: ")
        search_keyword = search_keyword.lower()
        for vehicle in self.vehicles:
            if search_keyword in vehicle.vehicle_name.lower() or search_keyword in vehicle.license_plate.lower():
                print(f'{vehicle.id:<15}{vehicle.vehicle_name:<25}{vehicle.license_plate:<15}{vehicle.base_maintenance_fee:<25}{vehicle.kilometers:<15}{vehicle.cost_per_km:<20}{vehicle.total_maintenance_cost:<25}{vehicle.maintenance_type:<25}')
        if not self.vehicles:
            print("Không tìm thấy phương tiện phù hợp!")
        pass


def main():
    manager = VehicleManager()
    while True:
        choice = input('''================ MENU ================
1. Hiển thị danh sách phương tiện
2. Thêm phương tiện mới
3. Cập nhật phương tiện
4. Xóa phương tiện
5. Tìm kiếm phương tiện
6. Thoát
=====================================
Nhập lựa chọn của bạn:
''')
        match choice:
            case '1':
                manager.show_all()
            case '2':
                manager.add_vehicle()
            case '3':
                manager.update_vehicle()
            case '4':
                manager.delete_vehicle()
            case '5':
                manager.search_vehicle()
            case '6':
                print("Cảm ơn bạn đã sử dụng hệ thống quản lý phương tiện!")
                break
            case _:
                print("Lựa chọn không hợp lệ. Vui lòng chọn số từ 1 đến 6.")
                
main()