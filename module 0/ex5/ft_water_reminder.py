# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_water_reminder.py                               :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: rkaspar <rkaspar@student.42mulhouse.fr>    +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/12/15 10:12:25 by rkaspar           #+#    #+#              #
#    Updated: 2026/12/15 10:13:58 by rkaspar          ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

def ft_water_reminder():
    last_watering = input("Days since last watering: ")
    if(int(last_watering) >= 2):
        print("Water the plants!")
    else:
        print("Plants are fine")