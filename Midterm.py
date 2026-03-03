#Q1
print((3+10**2/2) or 70.0)

#Q2
def is_valid_url(url):
# must be a string and must not contain spaces
    if " " in url:
        return False

# scheme check (simplified to http/https)
    if url[:7] == "http://":
        rest = url[7:]
    elif url[:8] == "https://":
        rest = url[8:]
    else:
        return False

# host ends at first "/" if there is one, otherwise the whole rest
    slash_pos = rest.find("/")
    if slash_pos == -1:
        host = rest
    else:
        host = rest[:slash_pos]

# host must exist
    if host == "":
        return False

# host must contain a dot that is not first or last
    if "." not in host:
        return False
    if host[0] == "." or host[-1] == ".":
        return False

# basic character check for host (letters, digits, '-', '.')
    allowed = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-."
    for ch in host:
        if ch not in allowed:
            return False

    return True


#Q3
import datetime

a = 7
b = 2
today = datetime.datetime.today()
day_of_week = today.weekday()
month_of_year = today.month
a = a + day_of_week
b += month_of_year

print(a)
print(b)
c = a + b
print(c)
d = "xyz" * (c // 3)
print(d)

#Q4
def palindrome(word):
    if word == word[::-1]:
        return True
    else:
        return False
print(palindrome("7798338247658278460338648728567428338977"))
print(palindrome("0974101607733149676776769413377061014790"))
print(palindrome("2704702208931031198668911301398022074072"))
print(palindrome("4257304920394478392772938744930294037524"))

#Q6
import random
random_numbers = []
for i in range(10):
    random_numbers.append(random.randint(1, 100))
# go through the list by index so we can modify elements
for i in range(len(random_numbers)):
    if random_numbers[i] > 50:
        # replace numbers greater than 50 with random number between 20 and 30
        random_numbers[i] = random.randint(20, 30)
    else:
        # replace numbers lower than or equal to 50 with "XX"
        random_numbers[i] = "XX"

# print final list
print(random_numbers)

#Q7
def days_since_birthday(birthday):
    # split the string by "-"
    parts = birthday.split("-")

    # extract birth year
    birth_year = int(parts[2])

    # assume current year is 2025
    current_year = 2025

    # calculate full years between (exclude birth and current year)
    full_years = current_year - birth_year - 1

    # convert years to days (ignore leap years)
    days = full_years * 365

    return days
print(days_since_birthday("19-03-2006"))

#Q8-


#Q9
a = 6
a = a - 2
print(a*2)
a = a * 2
print(a+1)
a = a // 3

#Q10
def longest_un_word(filename):
    longest = ""  # store longest word found so far

    with open(filename) as f:
        for line in f:
            words = line.split()  # split line into words
            for word in words:
                # check if word starts with "un"
                if len(word) >= 2 and word[0:2] == "un":
                    # if this word is longer than the current longest
                    if len(word) > len(longest):
                        longest = word  # update longest word

    return longest


