import random
import string
from faker import Faker


class GenDataForUser:

    @staticmethod
    def generate_random_string(length):
        letters = string.ascii_lowercase
        random_string = "".join(random.choice(letters) for i in range(length))
        return random_string

    @staticmethod
    def gen_user():

        # генерируем логин, пароль и имя курьера
        login = GenDataForUser.generate_random_string(10)
        password = GenDataForUser.generate_random_string(10)
        name = GenDataForUser.generate_random_string(10)

        # собираем тело запроса
        return {"login": login, "password": password, "firstName": name}

    @staticmethod
    def user_payload():
        return GenDataForUser.gen_user()

    @staticmethod
    def static_password():
        password = "12345678"
        return password

    @staticmethod
    def static_login():
        login = "Test_login1"
        return login

    @staticmethod
    def user_payload_static_credentials():
        return {
            "login": GenDataForUser.static_login(),
            "password": GenDataForUser.static_password(),
        }

    @staticmethod
    def static_nonexistent_password():
        nonexistent_password = "11123**7"
        return nonexistent_password

    @staticmethod
    def static_nonexistent_login():
        nonexistent_login = "nonuserabu17"
        return nonexistent_login

    @staticmethod
    def user_payload_static_nonexistent_credentials():
        return {
            "login": GenDataForUser.static_nonexistent_login(),
            "password": GenDataForUser.static_nonexistent_password(),
        }


class GenDataForOdred:

    fake = Faker()

    @staticmethod
    def gen_firstName_from_create_order():

        firstName = GenDataForOdred.fake.name()
        return firstName

    @staticmethod
    def gen_last_name_from_create_order():

        lastName = GenDataForOdred.fake.last_name()
        return lastName

    @staticmethod
    def gen_address_from_create_order():

        address = GenDataForOdred.fake.address()
        return address

    @staticmethod
    def gen_metro_station_from_create_order():

        metroStation = random.randint(1, 10)
        return metroStation

    @staticmethod
    def gen_phone_from_create_order():

        phone = str(GenDataForOdred.fake.phone_number())
        return phone

    @staticmethod
    def gen_rent_time_from_create_order():

        rentTime = random.randint(1, 7)
        return rentTime

    @staticmethod
    def gen_delivery_date_from_create_order():

        deliveryDate = str(GenDataForOdred.fake.date_between())
        return deliveryDate

    @staticmethod
    def gen_comment_from_create_order():

        comment = GenDataForOdred.fake.sentence()
        return comment

    @staticmethod
    def order_payload_without_color():
        return {
            "lastName": GenDataForOdred.gen_last_name_from_create_order(),
            "address": GenDataForOdred.gen_address_from_create_order(),
            "metroStation": GenDataForOdred.gen_metro_station_from_create_order(),
            "phone": GenDataForOdred.gen_phone_from_create_order(),
            "rentTime": GenDataForOdred.gen_rent_time_from_create_order(),
            "deliveryDate": GenDataForOdred.gen_delivery_date_from_create_order(),
            "comment": GenDataForOdred.gen_comment_from_create_order(),
        }