def ft_count_harvest_seasonest_recursive():
    days = input("Days until harvest: ")
    if int(days) > 0:
        ft_recursive_count(days)
    print("harvest time!")


def ft_recursive_count(days: int):
    if int(days) > 1:
        ft_recursive_count(int(days) - 1)
    print("Day", days)
