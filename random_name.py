import csv
from faker import Faker

fake = Faker("en_US")  # английская локаль

with open("names_english.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["name", "lastname"])

    for _ in range(100):
        writer.writerow([fake.first_name(), fake.last_name()])

print("600 имён сохранены в names_english.csv")
