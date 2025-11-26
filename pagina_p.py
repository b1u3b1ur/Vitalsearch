from flask import Flask, redirect, url_for, session, request, render_template, jsonify
from threading import Thread
import socket
import os

folder = os.getcwd()
client_host = set()
SERVER_HOST = "0.0.0.0"
SERVER_PORT = 5002
separator_token = "<SEP>"
s = socket.socket()
s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
s.bind((SERVER_HOST, SERVER_PORT))
s.listen(5)
message = None

def Inicio_de_mensajes():
    def decode(cs):
        global message
        while True:
            try:
                message = cs.recv(1024).decode()
                message = message.replace(separator_token, ":")
                print(message)
                if not message:
                    print("[!] No hay respuesta.")
                else: 
                    message = message
                for client_socket in client_host.copy():
                    if client_socket != cs:
                        try:
                            client_socket.send(message.encode())
                        except:
                            client_host.remove(client_socket)
                            client_socket.close()
            except:
                print("[!] Conexión cerrada.")
                break
    
    client_socket, client_address = s.accept()
    print(f"{client_address}")
    client_host.add(client_socket)
    t = Thread(target=decode, args=(client_socket,))
    t.daemon = True  
    t.start()
# def msg():

def first():
    global info
    global message
    while True:
        if request.method == "POST":
            info = request.form['entrada']
            print(f'>.{info}')
            if message is None:
                a = "No hay mensajes"
            else:
                a = message
        if request.method == "GET": 
            a = "esperando respuesta..."
            Inicio_de_mensajes()
        return render_template('pagina_h.html', value ='Omg', text = a)

app = Flask(__name__,template_folder=folder,static_folder=folder)
app.config['SECRET_KEY']= 'Shhhh'
app.add_url_rule('/', 'first', first, methods=['GET','POST'])

# Lo que sea que siga #

app.run()