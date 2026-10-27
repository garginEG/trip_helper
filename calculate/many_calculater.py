
all_money = int(input('Введите на сколько денег вы планируете поездку:'))
ticet_price = int(input('Введите стоимость билетов:'))
hotel_price = int(input('Введите стоимость вашего проживания (отеля и тд):'))
eat_price = int(input('Введите примерную стоимость питания, которую вы готовы потратить:'))
other_price = int(input('Введите сумму которую вы отложитк на досуг:'))

all_expense = 0
remainder = 0


def check_expense():
    all_expense = ticet_price + hotel_price + eat_price + other_price
    remainder = all_money - all_expense
    if all_expense <= all_money:
        print('Считаю результаты... Переходим к следующему этапу...')
        print (all_expense , 'Общая стоимость ваших расходов')
        print (remainder , 'Сумма оставшихся денег')
    else:
        print('Ваши расходы больше количества денег' , '-' , all_expense)
    
    return all_expense , remainder

check_result_check_expense = check_expense()
print(check_result_check_expense)