print("================================", '0\n', "SCHOOL CLUB MEMBER BADGE" )
# SCHOOL CLUB MEMBER BADGE
# ================================
print("Welcome to the School Club Member Badge Generator")
# ---------- PART 1: member details ----------
# YOUR CODE HERE
name=input("Enter your real name member:")
club=input("Enter the club name:")
# Ask for the member name and the club name with input().
# Save each answer in its own variable.

# ---------- PART 2: data types ----------
# YOUR CODE HERE
member_number = 8
points = 9.5
is_active = True
print(f"Member Number: {member_number} (Type: {type(member_number)})")
print(f"Points: {points} (Type: {type(points)})")
print(f"Is Active: {is_active} (Type: {type(is_active)})")

# ---------- PART 3: badge code ----------
# YOUR CODE HERE
badge_code = name[:3] + club[-1] + str(member_number)
print(f"Badge Code: {badge_code}")

# ---------- PART 4: final badge ----------
print("===== CLUB BADGE =====")
# YOUR CODE HERE
print("Member: " + name)
print("Club: " + club)
print("Code: " + badge_code)
print(f"Points: {points}")
print("===== CLUB BADGE =====")
# Print four lines: Member, Club, Code and Points | Active.
# Join the words and the values with +.
