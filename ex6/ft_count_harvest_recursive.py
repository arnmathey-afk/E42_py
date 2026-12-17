def ft_count_harvest_recursive():
    days = input("Days until harvest: ")
    ft_recursive_count(int(days))
    print("Harvest time!")


def ft_recursive_count(days):
    if days > 1:
        ft_recursive_count(days - 1)
    print("Day", days)
