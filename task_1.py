import datetime

class OnlineSalesRegisterCollector:

    def __init__(self):
        self.__name_items = []
        self.__number_items = 0
        self.__item_price = {'чипсы': 50, 'кола': 100, 'печенье': 45, 'молоко': 55, 'кефир': 70}
        self.__tax_rate = {'чипсы': 20, 'кола': 20, 'печенье': 20, 'молоко': 10, 'кефир': 10}

    #Создаем геттеры
    @property
    def name_items(self):
        """Геттер для получения name_items"""
        return self.__name_items

    @property
    def number_items(self):
        """Геттер для получения number_items"""
        return self.__number_items
    
    #Стаические методы
    @staticmethod
    def get_telephone_number(telephone_number:int) -> str:
        """Статический метод возвращает номер покупателя начина с +7{номер телефона}"""
        if type(telephone_number) is not int:
            raise ValueError('Необходимо ввести цифры')
        if len(str(telephone_number)) > 10:
            raise ValueError('Необходимо ввести 10 цифр после "+7"')

        return f"+7{telephone_number}"
    
    @staticmethod
    def get_date_and_time() -> dict:
        """Статический метод возвращает дату и время покупки """
        date_and_time = []
        now = datetime.datetime.now()

        date = [
            ['часы', lambda x: x.hour],
            ['минуты', lambda x: x.minute],
            ['день', lambda x: x.day],
            ['месяц', lambda x: x.month],
            ['год', lambda x: x.year],
        ]

        for time in date:
            date_and_time.append(f'{time[0]}: {time[1](now)}')

        return date_and_time
    
    #Методы
    def add_item_to_cheque(self, name:str):
        """Метод добавляет товар в чек"""
        if len(name) <= 0 or len(name) > 40:
            raise ValueError('Нельзя добавить товар, если в его названии нет символов или их больше 40')
        elif name not in self.__item_price:
            raise NameError('Позиция отсутствует в товарном справочнике')
        
        self.__name_items.append(name)
        self.__number_items += 1

    def delete_item_from_check(self, name:str):
        """Метод удаляет товары из чека"""
        if name not in self.__item_price:
            raise NameError('Позиция отсутствует в товарном справочнике')
        
        self.__name_items.remove(name)
        self.__number_items -= 1

    def check_amount(self):
        """Метод считает общую сумму покупок"""
        total = [self.__item_price[item] for item in self.__name_items] 
        if self.__number_items > 10:
            return sum(total) * 0.9
        
        return sum(total)
        
    def twenty_percent_tax_calculation(self) -> int | float:
        """Метод рассчитывает НДС товаров, 
        у которых налоговая ставка 20%"""
        twenty_percent_tax = [item  for item in self.__name_items if self.__tax_rate.get(item) == 20 ] 
        total = [self.__item_price[item] for item in twenty_percent_tax] 

        result_sum = sum(price * 0.2 for price in total)
        if self.__number_items > 10:
            return result_sum * 0.9
        
        return result_sum
    
    def ten_percent_tax_calculation(self) -> int | float:
        """Метод рассчитывает НДС товаров, 
        у которых налоговая ставка 10%"""
        ten_percent_tax = [item  for item in self.__name_items if self.__tax_rate.get(item) == 10 ] 
        total = [self.__item_price[item] for item in ten_percent_tax] 

        result_sum = sum(price * 0.1 for price in total)
        if self.__number_items > 10:
            return result_sum  * 0.9
        
        return result_sum

    def total_tax(self) -> int | float:
        """Метод озвращает общую сумму НДС по чеку"""
        return (self.twenty_percent_tax_calculation() + self.ten_percent_tax_calculation())
    


