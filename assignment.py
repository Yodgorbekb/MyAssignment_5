import json
from math import ceil



def parse_line(line):
    items = line.split(",")
    
    if len(items) != 2:
        raise ValueError("expected 2 values")
    owner = items[0].strip()
    num = items[1].strip()
    if not num.isdigit():
        raise ValueError("books must be a whole number")
    num = int(num)
    if num < 1 or num > 50:
        raise ValueError("books must be from 1 to 50")
    return (owner, num)
        
        
assert parse_line("Gulnoza,12\n") == ("Gulnoza", 12)
assert parse_line(" Akmal , 30 ") == ("Akmal", 30)

def shelves_needed(books):
    return ceil(books / 25)
    
assert shelves_needed(60) == 3
assert shelves_needed(50) == 2
assert shelves_needed(1) == 1


def load_totals(filename):
    try:
        with open(filename, "r") as f:
            data = json.load(f)
            return data
    except FileNotFoundError:
        return {}


assert load_totals("no_such_file.json") == {}


totals = load_totals("totals.json")


lines = []
found = True

try:
    with open("today.csv", "r") as f:
        f.readline()  
        for line in f:
            lines.append(line)
except FileNotFoundError:
    print("File today.csv not found")
    found = False

if found:
    
    accepted = 0
    rejected = 0
    today_books = 0
    errors = []


    line_num = 2
    for line in lines:
        if line.strip() == "":
            line_num += 1
            continue

        try:
            donor, books = parse_line(line)
            totals[donor] = totals.get(donor, 0) + books
            today_books += books
            accepted += 1
        except ValueError as error:
            rejected += 1
            errors.append(f"line {line_num}: {error}")

        line_num += 1


    with open("errors.txt", "w") as f:
        for err in errors:
            f.write(err + "\n")

    with open("totals.json", "w") as f:
        json.dump(totals, f, indent=2)


    with open("history.txt", "a") as f:
        f.write(f"{accepted} accepted, {rejected} rejected, {today_books} books\n")

    print(f"Accepted donations: {accepted}")
    print(f"Rejected donations: {rejected}")
    print(f"Books today: {today_books}")
    print(f"Shelves needed: {shelves_needed(today_books)}")

    if len(totals) == 0:
        print("Totals: none")
    else:
        print("Totals:")
        for owner, num in totals.items():
            print(f"  {owner}: {num}")

        top_owner = ""
        top_num = 0
        for owner, num in totals.items():
            if num > top_num:
                top_num = num
                top_owner = owner

        print(f"Top donor: {top_owner} ({top_num} books)")
