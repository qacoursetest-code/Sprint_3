import datetime

class OnlineSalesRegisterCollector:

    def __init__(self):
        self.__name_items = []
        self.__number_items = 0
        self.__item_price = {'чипсы': 50, 'кола': 100, 'печенье': 45, 'молоко': 55, 'кефир': 70}
        self.__tax_rate = {'чипсы': 20, 'кола': 20, 'печенье': 20, 'молоко': 10, 'кефир': 10}

    @property
    def name_items(self):
        return self.__name_items

    @property
    def number_items(self):
        return self.__number_items


    def add_item_to_cheque(self, name):
        try:
            if len(name) == 0 or len(name) > 40:
                raise ValueError('Нельзя добавить товар, если в его названии нет символов или их больше 40')
            if name not in self.__item_price:
                raise NameError(f'Позиция "{name}" отсутствует в товарном справочнике')
            self.__name_items.append(name)
            self.__number_items += 1
        except(ValueError, NameError) as e:
            print(f'{type(e).__name__}: {e}')       


    def delete_item_from_check(self, name):
        try: 
            if name not in self.__name_items:
                raise NameError(f'Позиция "{name}" отсутствует в чеке')   
            self.__name_items.remove(name)
            self.__number_items -= 1
        except NameError as e:
            print(f'{type(e).__name__}: {e}')
            

    def check_amount(self):
        total = []
        for name in self.__name_items:
            total.append(self.__item_price[name])
        if self.__number_items > 10:
            return sum(total) * 0.9
        return sum(total)


    def twenty_percent_tax_calculation(self):
        twenty_percent_tax = []
        for name in self.__name_items:
            if self.__tax_rate[name] == 20:
                twenty_percent_tax.append(name)
        total = []
        for name in twenty_percent_tax:
            total.append(self.__item_price[name])
        if self.__number_items > 10:
            return sum(total) * 0.2 * 0.9
        return sum(total) * 0.2


    def ten_percent_tax_calculation(self):
        ten_percent_tax = []
        for name in self.__name_items:
            if self.__tax_rate[name] == 10:
                ten_percent_tax.append(name) 
        total = []
        for name in ten_percent_tax:
            total.append(self.__item_price[name])
        if self.__number_items > 10:
            return sum(total) * 0.1 * 0.9
        return sum(total) * 0.1

    def total_tax(self):
        return self.twenty_percent_tax_calculation() + self.ten_percent_tax_calculation()

    @staticmethod
    def get_telephone_number(telephone_number):
        if type(telephone_number) != int:
            raise ValueError('Необходимо ввести цифры')
        if len(str(telephone_number)) != 10: # len() не работает с int, поэтому перевожу число в строку
            raise ValueError('Необходимо ввести 10 цифр после "+7"')
        return f'Номер покупателя: +7{telephone_number}'


# Проверки по тестовым данным
collector = OnlineSalesRegisterCollector()

# Проверка добавления покупки в чек
for item in ['чипсы', 'кола', 'молоко', 'колбаса', '']:
    collector.add_item_to_cheque(item)
# Проверка геттеров что добавились только нужные товары
print(f'Товары в чеке: {collector.name_items}')
print(f'Кол-во товаров: {collector.number_items}')
# Проверка количества и суммы НДС после добавления
print(f'Сумма чека: {collector.check_amount()}')
print(f'Сумма НДС: {collector.total_tax()}')
print('Добавление товаров завершено\n')


# Проверка удаления покупки из чека
for item in ['колбаса', 'чипсы']:
    collector.delete_item_from_check(item)
print('Удаление товаров завершено')
# Проверка геттеров что удалились только нужные твоары
print(f'Товары в чеке: {collector.name_items}')
print(f'Кол-во товаров: {collector.number_items}')
# Проверка количества и суммы НДС после удаления
print(f'Сумма чека: {collector.check_amount()}')
print(f'Сумма НДС: {collector.total_tax()}')
print('Удаление товаров завершено\n')

#Проверка на номер
try:
    print(OnlineSalesRegisterCollector.get_telephone_number(9123456789))
except ValueError as e:
    print(f'{type(e).__name__}: {e}')

try:
    print(OnlineSalesRegisterCollector.get_telephone_number('9123456789'))
except ValueError as e:
    print(f'{type(e).__name__}: {e}')

try:
    print(OnlineSalesRegisterCollector.get_telephone_number(91290))
except ValueError as e:
    print(f'{type(e).__name__}: {e}')
