# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_harvest_total.py                                :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: amathey <arn.mathey@gmail.com>             +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/12/16 08:46:10 by arnaudmathe       #+#    #+#              #
#    Updated: 2026/12/16 09:02:36 by arnaudmathey     ###   ########.ch        #
#                                                                              #
# **************************************************************************** #


def ft_harvest_total():
	d1 = input("Day 1 harvest: ")
	d2 = input("Day 2 harvest: ")
	d3 = input("Day 3 harvest: ")
	print("Total harvest: ",int(d1) + int(d2) + int(d3))