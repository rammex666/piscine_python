# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_count_harvest_recursive.py                      :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: rkaspar <rkaspar@student.42mulhouse.fr>    +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/12/15 10:21:24 by rkaspar           #+#    #+#              #
#    Updated: 2026/12/17 09:14:53 by rkaspar          ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

def ft_count_harvest_recursive():
    day = input("Days until harvest: ")
    count_harvest(int(day))

def count_harvest(day : int):
    if(day > 0):
        print(f"Day {day}")
        day-=1
        count_harvest(day)
    else:
       print("Harvest time!") 

# def main():
#     ft_count_harvest_recursive()

# if __name__ == '__main__':
#     main()