import tkinter as tk

from logic import import_members
from database import create_database, load_initial_members
from gui import GymApp


def main():
    create_database()

    members, rejected = import_members("members.csv")
    load_initial_members(members)

    window = tk.Tk()
    GymApp(window, rejected)
    window.mainloop()


if __name__ == "__main__":
    main()