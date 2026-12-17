# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_harvest_total.py                                :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: rkaspar <rkaspar@student.42mulhouse.fr>    +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/12/15 10:05:36 by rkaspar           #+#    #+#              #
#    Updated: 2026/12/15 10:09:36 by rkaspar          ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

def ft_harvest_total():
    day_1 = input("Day 1 harvest: ")
    day_2 = input("Day 2 harvest: ")
    day_3 = input("Day 3 harvest: ")
    print(f"Total harvest: {int(day_1) + int(day_2) + int(day_3)}")

# def main():
#     ft_harvest_total()

# if __name__ == '__main__':
#     main()