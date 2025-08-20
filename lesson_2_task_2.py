
def is_year_leap(year):

    if year % 4 == 0:

        if year % 100 == 0:

            return year % 400 == 0
        else:

            return True
    else:

        return False


test_year = 2020
result = is_year_leap(test_year)


print(f'год {test_year}: {result}')
