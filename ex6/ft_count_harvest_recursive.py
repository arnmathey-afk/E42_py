def ft_count_harvest_recursive():
    days = input("Days until harvest: ")
    if int(days) > 0:
        ft_recursive_count(days)
    print("Harvest time!")


def ft_recursive_count(days):
    if days > 1:
        ft_recursive_count(days - 1)
    print("Day", days)
