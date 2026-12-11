# Скрипт для обновления параметров в файле genparam.txt через браузер
import datetime
import threading
import webbrowser
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs

class ParamHandler(BaseHTTPRequestHandler):
    # Когда открываем страницу — показываем наш genparam.htm
    def do_GET(self):
        try:
            with open("genparam.htm", "r", encoding="utf-8") as f:
                html = f.read()
        except UnicodeDecodeError:
            with open("genparam.htm", "r", encoding="cp1251") as f:
                html = f.read()
        
        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(html.encode("utf-8"))

    # Когда нажимаем кнопку "Записать в файл" — обновляем genparam.txt и закрываем сервер
    def do_POST(self):
        content_length = int(self.headers["Content-Length"])
        post_data = self.rfile.read(content_length).decode("utf-8")
        params = parse_qs(post_data)

        try:
            with open("genparam.txt", "r", encoding="utf-8-sig") as f:
                lines = f.readlines()
        except UnicodeDecodeError:
            with open("genparam.txt", "r", encoding="cp1251") as f:
                lines = f.readlines()

        # Обычные текстовые поля
        myname = params.get("myname", [""])[0].strip()
        drug = params.get("drug", [""])[0].strip()
        doze = params.get("doze", [""])[0].strip()
        perday = params.get("perday", [""])[0].strip()

        if myname: lines[1] = myname + "\n"
        if drug: lines[5] = drug + "\n"
        if doze: lines[7] = doze + "\n"
        if perday: lines[9] = perday + "\n"

        # Переводим дату из календаря (2023-05-15T18:30) в формат "2023, 5, 15, 18, 30"
        hrtstart_raw = params.get("hrtstart", [""])[0].strip()
        if hrtstart_raw:
            dt = datetime.datetime.strptime(hrtstart_raw, "%Y-%m-%dT%H:%M")
            lines[3] = f"{dt.year}, {dt.month}, {dt.day}, {dt.hour}, {dt.minute}\n"

        # Переводим дату рождения из календаря (1995-12-03) в формат "1995, 12, 03"
        bday_raw = params.get("bday", [""])[0].strip()
        if bday_raw:
            bd = datetime.datetime.strptime(bday_raw, "%Y-%m-%d")
            lines[11] = f"{bd.year}, {bd.month:02d}, {bd.day:02d}\n"

        with open("genparam.txt", "w", encoding="utf-8") as f:
            f.writelines(lines)

        # Отправляем ответ в браузер
        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write("<h3>Готово! Файл genparam.txt обновлён. Эту вкладку можно закрыть.</h3>".encode("utf-8"))

        # Останавливаем сервер в отдельном потоке
        threading.Thread(target=self.server.shutdown).start()

print("Открываю форму в браузере...")
server = HTTPServer(("localhost", 8000), ParamHandler)
webbrowser.open("http://localhost:8000")
server.serve_forever()
print("Сервер остановлен.")