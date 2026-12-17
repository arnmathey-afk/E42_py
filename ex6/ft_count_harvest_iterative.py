# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_count_harvest_iterative.py                      :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: amathey <arn.mathey@gmail.com>             +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/12/16 10:50:06 by arnaudmathe       #+#    #+#              #
#    Updated: 2026/12/17 09:08:44 by arnaudmathey     ###   ########.ch        #
#                                                                              #
# **************************************************************************** #

def ft_count_harvest_iterative():
	days = input("Days until harvest: ")
	day = range(1,int(days) + 1 ,1)
	for d in day:
		print("Day",d)
	print("Harvest time!")