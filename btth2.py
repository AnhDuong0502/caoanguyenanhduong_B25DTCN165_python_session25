from tabulate import tabulate


class NetflixAccount:
    platform_name = "Netflix"
    max_profiles = 5

    def __init__(self, email):
        self.email = email
        self.__password = ""
        self.__plan = "Basic"
        self.profiles = []

    @property
    def password(self):
        return "********"

    @password.setter
    def password(self, new_password):
        if len(new_password) < 6:
            raise ValueError("Password is too short")

        self.__password = new_password

    @property
    def plan(self):
        return self.__plan

    @staticmethod
    def validate_email(email):
        return "@" in email and "." in email

    @classmethod
    def update_max_profiles(cls, new_limit):
        cls.max_profiles = new_limit

    def add_profile(self, profile_name):
        if len(self.profiles) >= NetflixAccount.max_profiles:
            print(
                "Đã đạt giới hạn số lượng Profile trên tài khoản này"
            )
            return

        self.profiles.append(profile_name)
        print("Thêm Profile thành công!")

    def upgrade_plan(self, new_plan):
        valid_plans = [
            "Basic",
            "Standard",
            "Premium"
        ]

        if new_plan not in valid_plans:
            print("Gói cước không hợp lệ!")
            return

        self.__plan = new_plan
        print(
            f"Nâng cấp gói cước thành công: {self.__plan}"
        )

    def display_info(self):
        profile_list = (
            ", ".join(self.profiles)
            if self.profiles
            else "Chưa có Profile"
        )

        data = [
            ["Email", self.email],
            ["Password", self.password],
            ["Plan", self.plan],
            ["Profiles", profile_list],
            ["Max Profiles", NetflixAccount.max_profiles]
        ]

        print(
            tabulate(
                data,
                headers=["Field", "Value"],
                tablefmt="fancy_grid"
            )
        )


current_account = None


def register_account():
    global current_account

    print("\n--- ĐĂNG KÝ TÀI KHOẢN MỚI ---")

    while True:
        email = input("Nhập email: ").strip()

        if NetflixAccount.validate_email(email):
            break

        print(
            "Email không hợp lệ, vui lòng chứa ký tự '@' và '.'"
        )

    account = NetflixAccount(email)

    while True:
        try:
            password = input(
                "Nhập mật khẩu: "
            ).strip()

            account.password = password
            break

        except ValueError as error:
            print(error)

    current_account = account

    print("Đăng ký tài khoản thành công!")


def view_account():
    if current_account is None:
        print(
            "Vui lòng đăng ký tài khoản trước (Chức năng 1)"
        )
        return

    print("\n--- THÔNG TIN TÀI KHOẢN ---")
    current_account.display_info()


def add_profile():
    if current_account is None:
        print(
            "Vui lòng đăng ký tài khoản trước (Chức năng 1)"
        )
        return

    print("\n--- THÊM PROFILE ---")

    profile_name = input(
        "Nhập tên Profile: "
    ).strip()

    if not profile_name:
        print("Tên Profile không được để trống")
        return

    current_account.add_profile(profile_name)


def upgrade_plan():
    if current_account is None:
        print(
            "Vui lòng đăng ký tài khoản trước (Chức năng 1)"
        )
        return

    print("\n--- NÂNG CẤP GÓI CƯỚC ---")
    print("1. Basic")
    print("2. Standard")
    print("3. Premium")

    choice = input(
        "Chọn gói cước: "
    ).strip()

    plan_map = {
        "1": "Basic",
        "2": "Standard",
        "3": "Premium"
    }

    if choice not in plan_map:
        print("Lựa chọn không hợp lệ!")
        return

    current_account.upgrade_plan(
        plan_map[choice]
    )


def update_policy():
    print(
        "\n--- CẬP NHẬT CHÍNH SÁCH NETFLIX ---"
    )

    print(
        f"Giới hạn hiện tại: {NetflixAccount.max_profiles}"
    )

    try:
        new_limit = int(
            input(
                "Nhập giới hạn Profile mới: "
            )
        )

        if new_limit <= 0:
            print(
                "Giới hạn phải lớn hơn 0"
            )
            return

    except ValueError:
        print("Dữ liệu không hợp lệ!")
        return

    NetflixAccount.update_max_profiles(
        new_limit
    )

    print(
        f"Đã cập nhật giới hạn Profile toàn hệ thống thành {NetflixAccount.max_profiles}"
    )


while True:
    choice = input(
        """
===== NETFLIX ACCOUNT MANAGER =====
1. Đăng ký tài khoản mới
2. Xem thông tin tài khoản
3. Thêm người xem
4. Nâng cấp gói cước
5. Cập nhật chính sách Netflix
6. Thoát chương trình
===================================
Chọn chức năng (1-6):
"""
    ).strip()

    match choice:
        case "1":
            register_account()

        case "2":
            view_account()

        case "3":
            add_profile()

        case "4":
            upgrade_plan()

        case "5":
            update_policy()

        case "6":
            print(
                "Cảm ơn bạn đã sử dụng Netflix Account Manager!"
            )
            break

        case _:
            print("Lựa chọn không hợp lệ!")

