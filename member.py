class BasicMember:
    base_price = 200.00

    def __init__(self, member_id, name, join_date, visits):
        self.member_id = member_id
        self.name = name
        self.join_date = join_date
        self.visits = visits

    @property
    def visits(self):
        return self._visits

    @visits.setter
    def visits(self, value):
        if isinstance(value, bool) or not isinstance(value, int):
            raise ValueError("Visits must be a whole number.")
        if value < 0:
            raise ValueError("Visits cannot be negative.")
        self._visits = value

    def get_discount(self):
        if self.visits >= 15:
            return 0.10
        elif self.visits >= 8:
            return 0.05
        return 0.00

    def calculate_fee(self):
        discount = self.get_discount()
        fee = self.base_price - (self.base_price * discount)
        return round(fee, 2)


class StandardMember(BasicMember):
    base_price = 350.00


class PremiumMember(BasicMember):
    base_price = 500.00


if __name__ == "__main__":
    examples = [
        BasicMember("M01", "Alice Brown", "2026-01-05", 12),
        StandardMember("M03", "Chipo Moyo", "2026-02-01", 8),
        PremiumMember("M02", "Brian Dube", "2026-01-12", 20),
    ]

    for member in examples:
        print(member.name, f"R{member.calculate_fee():.2f}")