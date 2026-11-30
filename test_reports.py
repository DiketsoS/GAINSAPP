from logic import import_members

from database import create_database, load_initial_members
from reports import generate_report

create_database()

members, rejected = import_members("members.csv")
load_initial_members(members)

total = generate_report(rejected)
print("TOTAL FEES:", total)