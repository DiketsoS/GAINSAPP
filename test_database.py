from logic import import_members
from database import (
    create_database,
    load_initial_members,
    list_members,
    find_member,
    add_member,
    update_visits,
    remove_member,
    test_transaction,
)

create_database()
members, rejected = import_members("members.csv")
load_initial_members(members)

print("Total members:", len(list_members()))
print("Find M09:", find_member("M09"))
print("Update M02:", update_visits("M02", 25))
print("M02 after update:", find_member("M02"))

duplicate = {
    "member_id": "M01",
    "name": "Duplicate Alice",
    "plan": "Basic",
    "join_date": members[0]["join_date"],
    "visits": 10,
}

print("Duplicate test:", add_member(duplicate))

print("Remove M08:", remove_member("M08"))
print("Members remaining:", len(list_members()))

print("Transaction:", test_transaction())
print("TEST99 lookup:", find_member("TEST99"))