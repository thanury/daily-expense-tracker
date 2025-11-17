import csv
from datetime import datetime


FILE = "expenses.csv"


def add_expense():
    date = datetime.now().strftime("%Y-%m-%d")
    description = input("Descrição do gasto: ")
    amount = float(input("Valor (R$): "))

    with open(FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([date, description, amount])

    print(f"Gasto registrado: {description} — R${amount:.2f}")


def list_expenses():
    print("\n=== Lista de gastos ===")
    total = 0

    with open(FILE, "r") as f:
        reader = csv.reader(f)
        next(reader)  # pular cabeçalho

        for row in reader:
            date, description, amount = row
            amount = float(amount)
            print(f"{date} | {description} | R${amount:.2f}")
            total += amount

    print(f"\nTotal gasto: R${total:.2f}\n")


def menu():
    while True:
        print("=== Daily Expense Tracker ===")
        print("1. Adicionar gasto")
        print("2. Listar gastos")
        print("3. Sair")

        choice = input("Escolha: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            list_expenses()
        elif choice == "3":
            print("Saindo...")
            break
        else:
            print("Opção inválida")


if __name__ == "__main__":
    menu()
