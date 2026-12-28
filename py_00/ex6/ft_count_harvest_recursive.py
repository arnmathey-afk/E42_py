def ft_count_harvest_seasonest_recursive():
    days = input("Days until harvest_seasonest: ")
    if int(days) > 0:
        ft_recursive_count(days)
    print("harvest_seasonest time!")


def ft_recursive_count(days):
    if int(days) > 1:
        ft_recursive_count(int(days) - 1)
    print("Day", days)
