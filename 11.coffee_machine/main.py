coffee_company_logo = r"""
   ☕  BREWVERSE COFFEE  ☕
   ======================
        ( (
         ) )
      .........
      |       |]
      \       /
       `-----'
   Fresh • Strong • Daily
"""

coffee_menu = {
    "Espresso": {
        "water": 30,      # ml
        "milk": 0,        # ml
        "coffee": 18,     # g
        "money": 2.0      # $
    },
    "Latte": {
        "water": 30,      # ml
        "milk": 150,      # ml
        "coffee": 18,     # g
        "money": 3.5      # $
    },
    "Cappuccino": {
        "water": 30,      # ml
        "milk": 100,      # ml
        "coffee": 18,     # g
        "money": 3.0      # $
    }
}



def user_choice(user_input):
    if user_input=='1':
        return "Espresso"
    elif user_input=='2':
        return "Latte"
    elif user_input=='3':
        return "Cappuccino"
    elif user_input=='off':
         return 0
 

def quantity_check(cofee,current_resources):
    
    print(coffee_menu[cofee]["water"])
    if current_resources["water"]>coffee_menu[cofee]["water"]:
        if current_resources["milk"]>coffee_menu[cofee]["milk"]:
            if current_resources["coffee"]>coffee_menu[cofee]["coffee"]:
                 return 1
            else:
                    return "Sorry, there is not enough coffee"
        else:
                    return "Sorry, there is not enough milk"
    else:
        return "Sorry there is not enough water"

def coins_process(quarters,dimes,nickle,pennies):
     sum_quarter=int(quarters)*0.25
     sum_dimes=int(dimes)*0.10
     sum_nickles=int(nickle)*0.05
     sum_pennies=int(pennies)*0.01
     total_sum=sum_quarter+sum_pennies+sum_dimes+sum_nickles
     return total_sum

def remaining_quantity(cofee_input,resources):
    resources["water"]= resources["water"]-coffee_menu[cofee_input]["water"]    
    resources["milk"]= resources["milk"]-coffee_menu[cofee_input]["milk"]
    resources["coffee"]=resources["coffee"]-coffee_menu[cofee_input]["coffee"]
    resources["money"]=resources["money"]+coffee_menu[cofee_input]["money"]
    return resources

def resource_report(resources):
    return  f"""water is in {resources["water"]}\nmilk is in {resources["milk"]}\ncoffee is in {resources["coffee"]}\nmoney is in {resources["money"]}\n"""

resources={
   
        "water": 200,      # ml
        "milk": 200,      # ml
        "coffee": 100,     # g
        "money": 0.0      # $
    
}

print(coffee_company_logo)

machine_working=True

while machine_working:
    # print(f"current resources are \n")
    # print(resource_report(resources))
    user_input=input("What would you like? \n1.Espresso \n2.Latte \n3.Capuccino")
    user=user_choice(user_input)
    if user==0 :
        break         
    quantity=quantity_check(user,resources)
    if quantity==1:
        quarters=input("How many quarters?")
        if quarters=='off':
             break
        dimes=input("How many dimes?")
        if dimes=='off':
             break
        nickles=input("How many nickles?")
        if nickles=='off':
             break
        pennies=input("How many pennies?")
        if  pennies=='off':
            break
        coins_sum=coins_process(quarters,dimes,nickles,pennies)
        coffee_price=coffee_menu[user]["money"]
        if coins_sum>=coffee_price:
             print(f"here is your change ${coins_sum-coffee_price} \n and here is your {user}")
             resources=remaining_quantity(user,resources)
        else:
             print(f"not sufficient money for {user} money refunded ${coins_sum}")

    else:
        print(quantity)