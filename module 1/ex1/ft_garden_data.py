# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_garden_data.py                                  :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: rkaspar <rkaspar@student.42mulhouse.fr>    +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/12/17 09:36:55 by rkaspar           #+#    #+#              #
#    Updated: 2026/12/17 09:42:14 by rkaspar          ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

class Plant:
    def __init__(self, name : str, height : int, age : int):
        self.__name = name
        self.__height = height
        self.__age = age

    def show(self):
        print(f"{(self.__name).title()}: {self.__height}cm, {self.__age} days old")

# def main():
#     a = Plant("Rose", 25, 30)
#     a.show()

# if __name__ == '__main__':
#     main()