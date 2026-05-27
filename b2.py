# if donor_age >= 18 or donor_weight >= 50: sai ở OR phải dùng AND 

# donor_age >= 18  → 16 >= 18  FALSE
# donor_weight >= 50 → 55 >= 50  TRUE

# or là thỏa mãn ít nhất 1 điều kiện đúng, and là phải tất cả đều đúng
print("---- BLOOD DONOR SCREENING SYSTEM ----")

donor_age = int(input("Enter donor's age: "))
donor_weight = float(input("Enter donor's weight (kg): "))
if donor_age >= 18 and donor_weight >= 50:
    print("Result: ELIGIBLE. Please proceed to the blood donation room.")
else:
    print("Result: NOT ELIGIBLE")
    if donor_age < 18 and donor_weight < 50:
        print("Reason: Underage and insufficient weight.")
    elif donor_age < 18:
        print("Reason: Underage (<18).")
    elif donor_weight < 50:
        print("Reason: Insufficient weight (<50kg).")