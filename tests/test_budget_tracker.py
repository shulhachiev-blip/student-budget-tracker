
import csv
import budget_tracker


def test_add_expense(monkeypatch, tmp_path):
    test_file = tmp_path / "expenses.csv"

    monkeypatch.setattr(
        budget_tracker, "FILE_NAME", str(test_file)
    )

    inputs = iter(["Food", "25", "Lunch"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    budget_tracker.add_expense()

    with open(test_file, newline="") as file:
        rows = list(csv.reader(file))

    assert rows[0] == ["Category", "Amount", "Description"]
    assert rows[1] == ["Food", "25.0", "Lunch"]


def test_show_summary(monkeypatch, tmp_path, capsys):
    test_file = tmp_path / "expenses.csv"

    with open(test_file, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Category", "Amount", "Description"])
        writer.writerow(["Food", 25, "Lunch"])
        writer.writerow(["Transport", 15, "Metro"])
        writer.writerow(["Food", 40, "Groceries"])

    monkeypatch.setattr(
        budget_tracker, "FILE_NAME", str(test_file)
    )

    budget_tracker.show_summary()

    output = capsys.readouterr().out

    assert "€65.00" in output
    assert "€15.00" in output
    assert "€80.00" in output


def test_add_invalid_amount(monkeypatch, tmp_path):
    test_file = tmp_path / "expenses.csv"

    monkeypatch.setattr(
        budget_tracker, "FILE_NAME", str(test_file)
    )

    inputs = iter(["Food", "invalid"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    budget_tracker.add_expense()

    assert not test_file.exists()
