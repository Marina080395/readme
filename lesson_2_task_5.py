def month_to_season(month_number):

    if month_number < 1 or month_number > 12:
        return None

    seasons = {
        (12, 1, 2): "Зима",
        (3, 4, 5): "Весна",
        (6, 7, 8): "Лето",
        (9, 10, 11): "Осень"
    }

    for months, season_name in seasons.items():
        if month_number in months:
            return season_name


if __name__ == "__main__":
    month_input = int(input("Введите номер месяца (1-12): "))
    season_result = month_to_season(month_input)
    if season_result:
        print(f"Сезон для месяца {month_input}: {season_result}")
    else:
        print("Неверный номер месяца.")
