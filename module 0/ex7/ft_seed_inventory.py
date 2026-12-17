# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_seed_inventory.py                               :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: rkaspar <rkaspar@student.42mulhouse.fr>    +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/12/17 09:15:41 by rkaspar           #+#    #+#              #
#    Updated: 2026/12/17 09:27:42 by rkaspar          ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    if (unit == "packets"):
        print(f"{seed_type.title()} seeds: {quantity} packets available")
    elif (unit == "area"):
        print(f"{seed_type.title()} seeds: {quantity} grams total")
    elif (unit == "grams"):
        print(f"{seed_type.title()} seeds: covers {quantity} square meters")
    else:
        print("Unknow unit type")

# def main():
#     ft_seed_inventory("tomato", 15, "packets")
#     ft_seed_inventory("carrot", 8, "grams")
#     ft_seed_inventory("lettuce", 12, "area")

# if __name__ == '__main__':
#     main()