# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_plant_age.py                                    :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: amathey <arn.mathey@gmail.com>             +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/12/16 09:05:17 by arnaudmathe       #+#    #+#              #
#    Updated: 2026/12/16 10:41:40 by arnaudmathey     ###   ########.ch        #
#                                                                              #
# **************************************************************************** #

def ft_plant_age():
	age = input("Enter plant age in days: ")
	if int(age) > 60:
		print("Plant is ready to harvest!")
	else:
		print("Plant needs more time to grow.")