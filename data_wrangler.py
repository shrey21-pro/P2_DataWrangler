RAW_DATA = """
  Alice ,  Alice@Email.com , 24
 bob ,bob@email.com, 30
 CHARLIE, charlie@spam.net ,  24
  dave  ,  , 31
 eve,eve@mail.org,27
 ALICE , alice@email.com , 24
 frank , frank@scam.biz , 19
 grace ,grace@email.com,  26
 heidi , heidi@@broken , 22
 Ivan , ivan@mail.org , 35
"""

CONFIG = (100, "Guest", "v1.2", "Guest")


STUDENT_NAME = "SHRIYANSH ANIL GULAVE"
ROLL_NO = "2126UDSM1083"


def section(title):
    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)


print(f"Name   : {STUDENT_NAME}")
print(f"Roll No: {ROLL_NO}")

section("1. STRING CLEANING")

lines = RAW_DATA.strip().split("\n")
print(f"Raw lines found: {len(lines)}")

records = []
for line in lines:
    parts = line.split(",")
    parts = [p.strip() for p in parts]
    name = parts[0].title()
    email = parts[1].lower()
    age = int(parts[2])
    records.append([name, email, age])
    print(f"  cleaned -> name={name!r:10} email={email!r:22} age={age}")

section("2. LIST PROCESSING")

names = [r[0] for r in records]
print("All names (with duplicates):", names)

unique_records = []
seen_names = []
for r in records:
    if r[0] not in seen_names:
        seen_names.append(r[0])
        unique_records.append(r)
print("Unique names:", seen_names)

def is_valid_email(email):
    return email.count("@") == 1 and "." in email.split("@")[-1] and email != ""

valid_email_names = [r[0] for r in unique_records if is_valid_email(r[1])]
print("Users with a valid email:", valid_email_names)

seen_names.sort(reverse=True)
print("Names sorted Z->A:", seen_names)

seen_names.remove("Frank")
print("After removing 'Frank' from the name list:", seen_names)

section("3. TUPLES")

max_rows, default_user, version, guest_label = CONFIG
print(f"Unpacked CONFIG -> max_rows={max_rows}, default_user={default_user}, "
      f"version={version}")
print("CONFIG.count('Guest') =", CONFIG.count("Guest"))
print("CONFIG.index('v1.2')  =", CONFIG.index("v1.2"))

try:
    CONFIG[0] = 500
except TypeError as err:
    print("Tuples cannot be changed ->", err)

section("4. SETS AND DOMAIN CHECKS")

valid_records = [r for r in unique_records if is_valid_email(r[1])]
domains = {r[1].split("@")[1] for r in valid_records}
print("Unique email domains:", sorted(domains))

banned_domains = {"spam.net", "scam.biz"}
print("Banned domains:      ", sorted(banned_domains))

found_banned = domains.intersection(banned_domains)
allowed_domains = domains.difference(banned_domains)
print("Banned domains actually seen:", sorted(found_banned))
print("Allowed domains:            ", sorted(allowed_domains))

banned_users = [r[0] for r in valid_records if r[1].split("@")[1] in banned_domains]
clean_records = [r for r in valid_records if r[1].split("@")[1] not in banned_domains]
print("Users removed for banned domains:", banned_users)

section("5. DICTIONARIES AND FINAL REPORT")

name_to_age = {r[0]: r[2] for r in clean_records}
print("Name -> Age:", name_to_age)

over_25 = {name: age > 25 for name, age in name_to_age.items()}
print("Over 25?   :", over_25)

print("\nFINAL SUMMARY")
print(f"{'Name':<10}{'Age':>5}   Over 25?")
print("-" * 28)
for name, age in name_to_age.items():
    print(f"{name:<10}{age:>5}   {over_25[name]}")

print("\nStatistics")
print(f"  Rows read            : {len(records)}")
print(f"  Duplicates removed   : {len(records) - len(unique_records)}")
print(f"  Invalid / no email   : {len(unique_records) - len(valid_records)}")
print(f"  Banned-domain users  : {len(banned_users)}")
print(f"  Clean users kept     : {len(clean_records)}")
print(f"  Average age (clean)  : {sum(name_to_age.values()) / len(name_to_age):.1f}")
print(f"  Oldest user          : {max(name_to_age, key=name_to_age.get)}")
