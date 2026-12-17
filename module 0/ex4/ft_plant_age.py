# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_plant_age.py                                    :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: rkaspar <rkaspar@student.42mulhouse.fr>    +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/12/15 10:10:13 by rkaspar           #+#    #+#              #
#    Updated: 2026/12/15 10:12:01 by rkaspar          ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

def ft_plant_age():
    age = input("Enter plant age in days: ")
    if(int(age) < 60):
        print("Plant is ready to harvest!")
    else:
        print("Plant needs more time to grow.")