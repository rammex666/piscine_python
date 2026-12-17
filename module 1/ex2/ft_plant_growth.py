# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_plant_growth.py                                 :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: rkaspar <rkaspar@student.42mulhouse.fr>    +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/12/17 09:43:12 by rkaspar           #+#    #+#              #
#    Updated: 2026/12/17 09:44:08 by rkaspar          ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

class Plant:
    def __init__(self, name : str, height : float, age : int):
        self.__name = name
        self.__height = height
        self.__age = age

    def show(self):
        print(f"{(self.__name).title()}: {self.__height}cm, {self.__age} days old")