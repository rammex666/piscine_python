# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_count_harvest_iterative.py                      :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: rkaspar <rkaspar@student.42mulhouse.fr>    +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/12/15 10:15:09 by rkaspar           #+#    #+#              #
#    Updated: 2026/12/15 10:21:17 by rkaspar          ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

def ft_count_harvest_iterative():
    day = input("Days until harvest: ")
    for i in range(1,int(day)+1):
        print(f"Day {i}")
    print("Harvest time!")

# def main():
#     ft_count_harvest_iterative()

# if __name__ == '__main__':
#     main()