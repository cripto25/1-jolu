cla
UserProfile

first_name
last_name
age
gender
country


def info


user1 = UserProfile('Айданек', 'Асанова', 22, 'Ж', 'KG')
print(user1.first_name)  # 'Айданек'
print(user1.info())  # 'Айданек', 'Асанова', 22, 'Ж', 'KG'

cl
Author

first_name
last_name
age
gender
country
city
phone_number


def info


auth1 = Author('Азамат', 'Асанбеков', 33, 'М', 'KG', 'Бишкек', 456)
print(auth1.info())  # 'Азамат', 'Асанбеков', 33, 'М', 'KG', 'Бишкек', 456