# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_water_reminder.py                               :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: amathey <arn.mathey@gmail.com>             +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/12/16 10:43:08 by arnaudmathe       #+#    #+#              #
#    Updated: 2026/12/16 10:46:34 by arnaudmathey     ###   ########.ch        #
#                                                                              #
# **************************************************************************** #

def ft_water_reminder():
	days = input("Days since last watering: ")
	if int(days) > 2:
		print("Water the plants!")
	else :
		print("Plants are fine")