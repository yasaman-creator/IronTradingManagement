# این کلاس وظیفه داره رشته اتصال رو از conn_direct.txt بخونه و به بقیه قسمتها بده
class SetConnection():
    def get_connection_str(self):
        with open("BE/conn_direct.txt") as f:
            return str(f.read())