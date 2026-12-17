# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_count_harvest_recursive.py                      :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: rkaspar <rkaspar@student.42mulhouse.fr>    +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/12/15 10:21:24 by rkaspar           #+#    #+#              #
#    Updated: 2026/12/15 10:22:22 by rkaspar          ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

def ft_count_harvest_recursive():
    day = input("Days until harvest: ")
    for i in range(1,int(day)+1):
        print(f"Day {i}")
    print("Harvest time!")