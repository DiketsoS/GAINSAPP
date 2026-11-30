from datetime import date
import zipfile

from database import list_members
from logic import calculate_fee, calculate_end_date, check_membership

TODAY = date(2026, 3, 25)


def generate_report(rejected):
    members = list_members()
    total_fees = 0
    discounted_members = 0

    try:
        with open("report.txt", "w", encoding="utf-8") as file:
            file.write("RIVERSIDE GYM MEMBERSHIP REPORT\n")
            file.write("=" * 40 + "\n")
            file.write(f"Report date: {TODAY}\n")
            file.write(f"Accepted members: {len(members)}\n")
            file.write(f"Rejected records: {len(rejected)}\n")

            file.write("\nMEMBER DETAILS\n")
            file.write("-" * 40 + "\n")

            for member in members:
                member_id, name, plan, date_text, visits = member
                join_date = date.fromisoformat(date_text)
                end_date = calculate_end_date(join_date)
                status = check_membership(end_date)
                fee = calculate_fee(plan, visits)

                total_fees += fee
                if visits >= 8:
                    discounted_members += 1

                file.write(f"\nMember ID: {member_id}\n")
                file.write(f"Name: {name}\n")
                file.write(f"Plan: {plan}\n")
                file.write(f"Join date: {join_date}\n")
                file.write(f"End date: {end_date}\n")
                file.write(f"Visits: {visits}\n")
                file.write(f"Membership status: {status}\n")
                file.write(f"Membership fee: R{fee:.2f}\n")

            file.write("\nREJECTED RECORDS\n")
            file.write("-" * 40 + "\n")
            for record in rejected:
                file.write(
                    f"CSV line {record['line']}: "
                    f"{record['member_id']} - {record['reason']}\n"
                )

            file.write("\nSUMMARY\n")
            file.write("-" * 40 + "\n")
            file.write(f"Total members: {len(members)}\n")
            file.write(f"Discounted members: {discounted_members}\n")
            file.write(f"Total membership fees: R{total_fees:.2f}\n")

        # Read the report back as a basic file-read test.
        with open("report.txt", "r", encoding="utf-8") as file:
            report_content = file.read()

        print("REPORT PREVIEW")
        print(report_content)

        # Append a completion message without replacing the report.
        with open("report.txt", "a", encoding="utf-8") as file:
            file.write("\nReport generated successfully.\n")

        with zipfile.ZipFile(
            "backup.zip", "w", compression=zipfile.ZIP_DEFLATED
        ) as backup:
            backup.write("report.txt")

        print("Report and ZIP backup created.")
        return total_fees

    except OSError as error:
        print("Unable to create or read report files:", error)
        return None