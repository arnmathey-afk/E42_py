# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_count_harvest_recursive.py                      :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: amathey <arn.mathey@gmail.com>             +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/12/16 10:54:40 by arnaudmathe       #+#    #+#              #
#    Updated: 2026/12/17 09:08:54 by arnaudmathey     ###   ########.ch        #
#                                                                              #
# **************************************************************************** #

def  ft_count_harvest_recursive():
	days = input("Days until harvest: ")
	ft_recursive_count(int(days))
	print("Harvest time!")

def ft_recursive_count(days):
	if days > 1:
		ft_recursive_count(days - 1)
	print("Day", days)
