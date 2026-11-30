import csv
from datetime import date, timedelta

VALID_PLANS = ("Basic", "Standard", "Premium")

PLAN_PRICES = {
    "Basic": 200.00,
    "Standard": 350.00,
    "Premium": 500.00,
}

# Fixed date used by the assignment for consistent status results.
TODAY = date(2026, 3, 25)


def import_members(filename):
    accepted = []
    rejected = []

    try:
        with open(filename, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            #clean the column headings
            reader.fieldnames = [heading.strip().lower() for heading in reader.fieldnames]

            for line_number, row in enumerate(reader, start=2):
                try:
                    member_id = row["member_id"].strip()
                    name = row["name"].strip()
                    plan = row["plan"].strip()
                    date_text = row["join_date"].strip()
                    visits_text = row["visits"].strip()

                    if not member_id:
                        raise ValueError("Member ID is required.")
                    if not name:
                        raise ValueError("Member name is required.")
                    if plan not in VALID_PLANS:
                        raise ValueError("Invalid membership plan.")

                    visits = int(visits_text)
                    if visits < 0:
                        raise ValueError("Visits cannot be negative.")

                    join_date = date.fromisoformat(date_text)

                    accepted.append({
                        "member_id": member_id,
                        "name": name,
                        "plan": plan,
                        "join_date": join_date,
                        "visits": visits,
                    })

                except (ValueError, KeyError, TypeError) as error:
                    rejected.append({
                        "line": line_number,
                        "member_id": (row.get("member_id") or "").strip(),
                        "reason": str(error),
                    })

    except OSError as error:
        print("Unable to open the CSV file:", error)

    return accepted, rejected


def get_discount(visits):
    if visits >= 15:
        return 0.10
    elif visits >= 8:
        return 0.05
    return 0.00


def calculate_fee(plan, visits):
    if plan not in PLAN_PRICES:
        raise ValueError("Unknown membership plan.")
    if isinstance(visits, bool) or not isinstance(visits, int) or visits < 0:
        raise ValueError("Visits must be a non-negative whole number.")

    base_price = PLAN_PRICES[plan]
    discount = get_discount(visits)
    return round(base_price - (base_price * discount), 2)


def calculate_end_date(join_date):
    return join_date + timedelta(days=30)


def check_membership(end_date):
    difference = (end_date - TODAY).days

    if difference > 0:
        return f"Active, {difference} days left"
    elif difference < 0:
        return f"Expired, {abs(difference)} days ago"
    return "Expires today"


def find_member_by_id(members, search_id):
    for member in members:
        if member["member_id"] == search_id:
            return member
    return None


if __name__ == "__main__":
    members, rejected = import_members("members.csv")
    print("ACCEPTED MEMBERS")
    for member in members:
        print(member)

    print("\nREJECTED RECORDS")
    for record in rejected:
        print(record)

    print("\nSUMMARY")
    print("Accepted:", len(members))
    print("Rejected:", len(rejected))